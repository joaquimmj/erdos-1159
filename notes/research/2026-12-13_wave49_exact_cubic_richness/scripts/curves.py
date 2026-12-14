"""Scan of curve families on a point set S in PG(2,p):
  inv(d): all degree-d curves whose stabiliser in G (a group of collineations) is nontrivial =
          union over prime-order subgroups <g> (up to G-conjugacy) of the F_p-eigenspaces of
          F -> F o g. Exact (array over P^{dim-1}) when dim <= 4 (or dim = 5 and p^4 <= EX5),
          else random (dim-3)-nets with an explicit 95% detection threshold.
  gen(d): all degree-d curves, random (N_d - 3)-nets.
For every reported curve: m* = |S cap E| minus points on F_p-line components, |E(F_p)|, #singular F_p-points."""
import math, time
import numpy as np
from pgcore import *

EX5 = 3.0e7


def subgroup_reps(G, p):
    """Prime-order cyclic subgroups of G up to conjugacy: (generator, order, class size)."""
    reps = prime_order_classes(G, p)
    invs = [matinv(M, p) for M in G]
    seen = set(); out = []
    for M, o, n in reps:
        pw = [M]
        for _ in range(o - 2): pw.append(pw[-1] @ M % p)
        H = frozenset(proj_key(A, p) for A in pw)
        if H in seen: continue
        for B, Bi in zip(G, invs):
            seen.add(frozenset(proj_key(B @ A @ Bi % p, p) for A in pw))
        out.append((M, o, n))
    return out


def deriv_eval(coef, X, p, d):
    """Values of F and its 3 partials at points X."""
    mons = monomials(d)
    vals = []
    E = eval_monos(X, p, d)
    vals.append(E @ coef % p)
    for v in range(3):
        c2 = np.zeros(len(monomials(d - 1)), dtype=np.int64); ix = {m: i for i, m in enumerate(monomials(d - 1))}
        for i, m in enumerate(mons):
            if m[v] and coef[i]:
                mm = list(m); mm[v] -= 1
                c2[ix[tuple(mm)]] = (c2[ix[tuple(mm)]] + m[v] * coef[i]) % p
        vals.append(eval_monos(X, p, d - 1) @ c2 % p)
    return vals


class Plane:
    def __init__(self, p):
        self.p = p; self.P = all_points(p)
        self.lineP = None

    def describe(self, coef, d, S):
        """m*, |S cap E|, |E(F_p)|, #sing, #line components."""
        p = self.p; P = self.P
        F, Fx, Fy, Fz = deriv_eval(coef, P, p, d)
        Z = F == 0
        nZ = int(Z.sum())
        sing = int((Z & (Fx == 0) & (Fy == 0) & (Fz == 0)).sum())
        onS = (eval_monos(S, p, d) @ coef % p) == 0
        X = S[onS]
        # line components: every line meeting E in >= d+1 F_p-points is a component (Bezout).
        ZP = P[Z]; comps = []
        for i in range(0, len(P), 4000):
            cnt = ((P[i:i + 4000] @ ZP.T) % p == 0).sum(1)
            comps += (np.nonzero(cnt >= d + 1)[0] + i).tolist()
        onl = np.zeros(len(X), dtype=bool)
        for li in comps:
            onl |= (X @ P[li]) % p == 0
        return dict(m=int(len(X) - onl.sum()), raw=int(len(X)), nE=nZ, sing=sing, lines=len(comps))


def proxy_m(X, p, d):
    """|X| minus points of X on lines carrying >= d+1 points of X (certain line components)."""
    if len(X) < d + 1: return len(X)
    i, j = np.triu_indices(len(X), 1)
    ln = index_of(np.cross(X[i], X[j]) % p, p)
    u, c = np.unique(ln, return_counts=True)
    # a line with k points of X appears k(k-1)/2 times
    rich = u[c >= (d + 1) * d // 2]
    if len(rich) == 0: return len(X)
    P = all_points(p)
    on = ((X @ P[rich].T) % p == 0).any(1)
    return int(len(X) - on.sum())


def best_of(top, Bmap, d, S, plane, ndesc=3):
    """top: (m*, raw, y) sorted; describe the best few (re-computes m* independently in Python)."""
    best = None
    for m, raw, y in top[:ndesc]:
        coef = Bmap(y)
        desc = plane.describe(coef, d, S); desc['coef'] = coef.tolist(); desc['m_c'] = m
        if best is None or desc['m'] > best['m']: best = desc
    return best, len(top)


def scan_family(p, S, d, G, plane, budget_ops=3e8, seed=1, use_orbits=True, gen_budget=None, tau=None, exact_only=False):
    """Returns dict with inv (best m* per eigenspace family) and gen results."""
    res = {'inv': [], 'gen': None}
    s = len(S)
    if tau is None: tau = max(d + 2, int(math.ceil(0.2 * p)))
    Ed = eval_monos(S, p, d)
    reps = subgroup_reps(G, p) if G is not None else []
    for M, o, ncl in reps:
        if use_orbits:
            orb = orbits(S, M, p)
            rep = np.array([o_[0] for o_ in orb]); w = np.array([len(o_) for o_ in orb])
        else:
            rep = np.arange(s); w = np.ones(s, dtype=np.int64)
        for lam, B in eigenspaces(M, p, d):
            dd = len(B)
            conds = (Ed[rep] @ B.T) % p
            k95 = None; info = {}
            if dd == 1:
                c0 = int(w[conds[:, 0] == 0].sum()); top = [(c0, c0, np.array([1]))]; mode = 'single'
            elif dd <= 4 or (dd == 5 and p ** 4 <= EX5):
                t2 = tau
                while True:
                    top, info = run_hyperacc(p, conds, w, 0, tau=t2, lc=(d, B, S))
                    if not info.get('trunc'): break
                    t2 += 2
                mode = 'exact'
            elif exact_only:
                continue
            else:
                j = dd - 3; n = len(rep)
                per = n * (p + 1) + p * p
                T = int(max(200, min(budget_ops / per, 1e4)))
                top, info = run_hyperacc(p, conds, w, 1, T=T, seed=seed, tau=tau, lc=(d, B, S))
                k95 = detect_k95(n, j, info.get('good', T)); mode = 'rand'
                if info.get('skipped'):
                    res.setdefault('skipped', []).append((o, int(lam), dd)); continue
            best, nc = best_of(top, lambda y: (y @ B) % p, d, S, plane)
            if best is None: continue
            best.update(order=o, lam=int(lam), dim=dd, mode=mode, k95=k95, tau=tau, ncand=nc,
                        trunc=int(info.get('trunc', 0)),
                        k95_pts=None if k95 is None else int(k95 * np.median(w)))
            res['inv'].append(best)
    if gen_budget:
        N_d = (d + 1) * (d + 2) // 2; j = N_d - 3
        per = s * (p + 1) + p * p
        T = int(max(200, min(gen_budget / per, 3e6)))
        I = np.eye(N_d, dtype=np.int64)
        top, info = run_hyperacc(p, Ed, np.ones(s, dtype=np.int64), 1, T=T, seed=seed + 7, tau=tau, lc=(d, I, S))
        best, nc = best_of(top, lambda y: y, d, S, plane)
        if best is None: best = dict(m=None)
        best.update(T=T, k95=detect_k95(s, j, info.get('good', T)), ncand=nc, tau=tau, trunc=int(info.get('trunc', 0)))
        res['gen'] = best
    return res


def summarize_inv(inv):
    if not inv: return dict(best=None, exact_best=None, rand_k95_max=None)
    b = max(inv, key=lambda r: r['m'])
    ex = [r['m'] for r in inv if r['mode'] in ('exact', 'single')]
    rk = [r['k95_pts'] for r in inv if r['k95_pts'] is not None]
    return dict(best=b['m'], best_desc={k: b[k] for k in ('m', 'raw', 'nE', 'sing', 'lines', 'order', 'dim', 'mode')},
                exact_best=max(ex) if ex else None, rand_best=max([r['m'] for r in inv if r['k95'] is not None], default=None),
                rand_k95_max=max(rk) if rk else None, nfam=len(inv), anytrunc=any(r.get('trunc') for r in inv))
