"""Chvatal-Gomory closure experiments for the (1..C)-set polytope of PG(2,q).

P = { x in [0,1]^N : 1 <= sum_{P in L} x_P <= C for every line L }.

Facts used (memo, Lemma U): every CG closure P^(k) is invariant under the
collineation group; a nonempty invariant convex set contains its orbit
barycentre, which is the uniform point t*1 (point transitivity).  The same
holds for any Singer-invariant outer approximation R of P^(k).  Hence
emptiness is decided on uniform points only.

Algorithm (Gomory-type loop with orbit aggregation):
  level 0: R_0 = P (exact rows).
  level k -> k+1: repeatedly take a point x* of the current approximation
  (uniform endpoints first, then LP vertices for random objectives), solve
  the Fischetti-Lodi separation MIP for a CG cut of R_k (rows of R_k only,
  so the cut has rank <= k+1), verify it in exact rational arithmetic, and
  add its whole Singer orbit.  Stop when the uniform interval is empty.

Each accepted cut is stored with an exact multiplier vector u >= 0 on the rows
of the previous level: alpha <= u A (coordinatewise, valid since x >= 0) and
beta = floor(u b).
"""
import sys, json, random, time, math
from fractions import Fraction as Fr
import numpy as np
import scipy.sparse as sp
from scipy.optimize import milp, linprog, LinearConstraint, Bounds
from plane import plane, singer_perm


class Inst:
    def __init__(self, q, C):
        F, pts, idx, norm, lines = plane(q)
        self.q, self.C, self.N = q, C, len(pts)
        self.lines = lines
        self.sig = singer_perm(q)
        N = self.N
        rows = []
        for L in lines:
            rows.append(({P: -1 for P in L}, -1, ('lo', tuple(L))))
            rows.append(({P: 1 for P in L}, C, ('hi', tuple(L))))
        for P in range(N):
            rows.append(({P: 1}, 1, ('ub', P)))
        self.base_rows = rows

    def perm_coef(self, a, power):
        s = self.sig
        out = {}
        for j, v in a.items():
            jj = j
            for _ in range(power):
                jj = s[jj]
            out[jj] = v
        return out


def uniform_interval(rows, N):
    lo, hi = Fr(0), Fr(1)
    for a, b, _ in rows:
        S = sum(a.values())
        if S > 0:
            hi = min(hi, Fr(b, S))
        elif S < 0:
            lo = max(lo, Fr(b, S))
        elif b < 0:
            return None
    return (lo, hi) if lo <= hi else None


def to_mat(rows, N):
    r, c, v = [], [], []
    for i, (a, b, _) in enumerate(rows):
        for j, x in a.items():
            r.append(i); c.append(j); v.append(x)
    A = sp.csr_matrix((v, (r, c)), shape=(len(rows), N))
    bvec = np.array([b for _, b, _ in rows], dtype=float)
    return A, bvec


def separate(rows, N, xstar, K=6, tlim=60.0, delta=1e-3, extra_obj=None):
    """Max alpha.x* - beta over CG cuts of {Ax<=b, x>=0}. Returns (viol, alpha, beta, u)."""
    A, b = to_mat(rows, N)
    m = len(rows)
    nv = N + 1 + m  # alpha, beta, u
    c = np.zeros(nv)
    c[:N] = -np.asarray(xstar)
    c[N] = 1.0
    # tiny penalty on u to keep certificates clean
    c[N + 1:] = 1e-6
    # alpha_j - (A^T u)_j <= 0
    M1 = sp.hstack([sp.identity(N), sp.csr_matrix((N, 1)), -A.T]).tocsr()
    # u.b - beta <= 1 - delta
    M2 = sp.hstack([sp.csr_matrix((1, N)), sp.csr_matrix(np.array([[-1.0]])), sp.csr_matrix(b.reshape(1, -1))]).tocsr()
    cons = [LinearConstraint(M1, -np.inf, 0), LinearConstraint(M2, -np.inf, 1 - delta)]
    lb = np.concatenate([-K * np.ones(N), [-10 * K * N], np.zeros(m)])
    ub = np.concatenate([K * np.ones(N), [10 * K * N], np.ones(m)])
    integ = np.concatenate([np.ones(N + 1), np.zeros(m)])
    res = milp(c, constraints=cons, bounds=Bounds(lb, ub), integrality=integ,
               options={"time_limit": tlim, "disp": False})
    if res.x is None:
        return None
    x = res.x
    alpha = [int(round(v)) for v in x[:N]]
    beta = int(round(x[N]))
    u = x[N + 1:]
    viol = float(np.dot(alpha, xstar) - beta)
    return viol, alpha, beta, u, res.status


def exact_cert(rows, N, alpha):
    """Find exact u >= 0 with u A >= alpha minimising u b; return (beta=floor(ub), u dict) or None."""
    A, b = to_mat(rows, N)
    m = len(rows)
    res = linprog(b, A_ub=-A.T, b_ub=-np.array(alpha, dtype=float), bounds=[(0, None)] * m, method='highs')
    if res.status != 0:
        return None
    u = res.x
    for den in (1, 2, 3, 4, 6, 12, 24, 60, 120, 840, 2520, 27720, 10 ** 6):
        ud = {}
        for i, v in enumerate(u):
            if v > 1e-12:
                f = Fr(v).limit_denominator(den)
                if f > 0:
                    ud[i] = f
        # exact check
        lhs = [Fr(0)] * N
        for i, f in ud.items():
            for j, x in rows[i][0].items():
                lhs[j] += f * x
        if all(lhs[j] >= alpha[j] for j in range(N)):
            ub_ = sum(f * rows[i][1] for i, f in ud.items())
            return math.floor(ub_), ud
    return None


def lp_point(rows, N, obj):
    A, b = to_mat(rows, N)
    res = linprog(obj, A_ub=A, b_ub=b, bounds=[(0, 1)] * N, method='highs')
    return None if res.status != 0 else res.x


def run(q, C, maxlevel=4, K=6, tlim=60.0, per_level=40, seed=1, log=print, nrand=12):
    random.seed(seed)
    inst = Inst(q, C)
    N = inst.N
    levels = [list(inst.base_rows)]
    hist = []
    iv = uniform_interval(levels[0], N)
    log(f"q={q} C={C} N={N} level 0 uniform interval {iv}")
    cutlog = []
    for lev in range(1, maxlevel + 1):
        prev = levels[-1]
        cur = list(prev)
        ncuts = 0
        fails = 0
        tried = 0
        while ncuts < per_level:
            iv = uniform_interval(cur, N)
            if iv is None:
                log(f"  level {lev}: uniform interval EMPTY after {ncuts} cut orbits -> CG rank <= {lev}")
                hist.append((lev, None, ncuts))
                return {"rank_ub": lev, "hist": hist, "cuts": cutlog}
            lo, hi = iv
            cands = [[float(hi)] * N, [float(lo)] * N]
            # random LP vertices of cur
            for _ in range(nrand):
                o = np.random.RandomState(random.randrange(10 ** 9)).randn(N)
                x = lp_point(cur, N, o)
                if x is not None:
                    cands.append(list(x))
            found = False
            for xs in cands:
                tried += 1
                r = separate(prev, N, xs, K=K, tlim=tlim)
                if r is None:
                    continue
                viol, alpha, beta, u, st = r
                if viol <= 1e-6:
                    continue
                ec = exact_cert(prev, N, alpha)
                if ec is None:
                    continue
                beta_e, ud = ec
                if sum(a * x for a, x in zip(alpha, xs)) <= beta_e + 1e-9:
                    continue
                # add Singer orbit
                a0 = {j: v for j, v in enumerate(alpha) if v}
                for pw in range(N):
                    cur.append((inst.perm_coef(a0, pw), beta_e, ('cut', lev)))
                ncuts += 1
                cutlog.append({"level": lev, "alpha": a0, "beta": beta_e,
                               "sum_alpha": sum(alpha), "nnz": len(a0),
                               "u": {str(i): str(f) for i, f in ud.items()},
                               "u_rows": {str(i): prev[i][2][0] for i in ud}})
                found = True
                log(f"  level {lev}: cut sum={sum(alpha)} nnz={len(a0)} beta={beta_e} viol={viol:.4f} "
                    f"coefs={sorted(set(alpha))} -> interval {uniform_interval(cur, N)}")
                break
            if not found:
                fails += 1
                log(f"  level {lev}: no violated cut at {len(cands)} candidate points (uniform endpoints {lo},{hi})")
                break
        iv = uniform_interval(cur, N)
        hist.append((lev, None if iv is None else (str(iv[0]), str(iv[1])), ncuts))
        if iv is None:
            log(f"  level {lev}: EMPTY -> CG rank <= {lev}")
            return {"rank_ub": lev, "hist": hist, "cuts": cutlog}
        levels.append(cur)
    return {"rank_ub": None, "hist": hist, "cuts": cutlog}


if __name__ == "__main__":
    q, C = int(sys.argv[1]), int(sys.argv[2])
    maxlevel = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    per = int(sys.argv[4]) if len(sys.argv) > 4 else 40
    tl = float(sys.argv[5]) if len(sys.argv) > 5 else 60
    t0 = time.time()
    out = run(q, C, maxlevel=maxlevel, per_level=per, tlim=tl)
    out["time"] = time.time() - t0
    with open(f"../out_cg_q{q}_C{C}.json", "w") as f:
        json.dump(out, f, indent=1, default=str)
    print("rank_ub", out["rank_ub"], "time", round(out["time"], 1))
