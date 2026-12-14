#!/usr/bin/env python3
"""Least cap C of H-invariant blocking sets, H a cyclic subgroup of the split torus of PG(2,q).

For q (prime, or 9, 27) and every cyclic subgroup H = <diag(g^a, g^b, 1)> of the split torus
T = {diag(x, y, 1)} (one representative per class under coordinate permutations and change of
generator), with |H| >= mmin, compute the least C in [4, Cmax] such that an H-invariant set S
with 1 <= |S cap L| <= C for every line L exists (CP-SAT, one worker, time limit per C).
Lemma P bound: the three homology parts of H have orders gcd(a', m), gcd(b', m), gcd(a'-b', m)
(m = |H|, exponents reduced to Z_m); an invariant (1..C)-set needs all three <= C, so the
lower bound max(4, homology order) is recorded without solving when it exceeds Cmax.
Output per group: q, m, (a', b') exponent triple {0, a', b'} in Z_m, #point orbits, result:
  'C=c' (exact: C = c feasible, all c' < c INFEASIBLE by CP-SAT, or excluded by Lemma P / c' < 4),
  '>=c' (lower bound; UNKNOWN beyond), with solver statuses.
CP-SAT INFEASIBLE verdicts are not certified (no proof log).
Usage: python3 torus_mincap.py q mmin Cmax tlimit
"""
import sys, math, itertools, time
from ortools.sat.python import cp_model


# ---------- finite field GF(q), q = p^r, elements as ints 0..q-1 (base-p digits = coefficients)
def make_field(q):
    p = next(d for d in range(2, q + 1) if q % d == 0)
    r = round(math.log(q, p))
    assert p ** r == q
    if r == 1:
        add = lambda u, v: (u + v) % p
        mul = lambda u, v: (u * v) % p
        neg = lambda u: (-u) % p
        return p, add, mul, neg
    # find a primitive polynomial x^r - sum c_i x^i
    def polymulmod(u, v, mod):
        # u, v lists of length r (coeffs low->high); mod: monic, coeffs low->high length r+1
        res = [0] * (2 * r - 1)
        for i, a in enumerate(u):
            if a:
                for j, b in enumerate(v):
                    res[i + j] = (res[i + j] + a * b) % p
        for k in range(2 * r - 2, r - 1, -1):
            c = res[k]
            if c:
                for i in range(r + 1):
                    res[k - r + i] = (res[k - r + i] - c * mod[i]) % p
        return res[:r]
    def to_list(u):
        return [(u // p ** i) % p for i in range(r)]
    def to_int(l):
        return sum(c * p ** i for i, c in enumerate(l))
    for cand in itertools.product(range(p), repeat=r):
        mod = list(cand) + [1]
        if mod[0] == 0:
            continue
        xpoly = to_list(p)  # the element 'x'
        cur = to_list(1); seen = set()
        ok = True
        for k in range(1, q):
            cur = polymulmod(cur, xpoly, mod)
            v = to_int(cur)
            if v == 1 and k < q - 1:
                ok = False; break
        if ok and v == 1:
            break
    exp = [0] * (q - 1); log = {}
    cur = to_list(1)
    for k in range(q - 1):
        exp[k] = to_int(cur); log[exp[k]] = k
        cur = polymulmod(cur, xpoly, mod)
    add = lambda u, v: to_int([(a + b) % p for a, b in zip(to_list(u), to_list(v))])
    neg = lambda u: to_int([(-a) % p for a in to_list(u)])
    def mul(u, v):
        if u == 0 or v == 0:
            return 0
        return exp[(log[u] + log[v]) % (q - 1)]
    return p, add, mul, neg


def setup(q):
    p, add, mul, neg = make_field(q)
    # primitive element
    n = q - 1
    def order(u):
        k, c = 1, u
        while c != 1:
            c = mul(c, u); k += 1
        return k
    g = next(u for u in range(2, q) if order(u) == n) if q > 2 else 1
    gp = [1] * n
    for i in range(1, n):
        gp[i] = mul(gp[i - 1], g)
    pts = []
    for x in range(q):
        for y in range(q):
            pts.append((x, y, 1))
    for x in range(q):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    idx = {P: i for i, P in enumerate(pts)}
    # lines: [u:v:w] normalised the same way; incidence u x + v y + w z = 0
    lines = pts
    def dot(L, P):
        return add(add(mul(L[0], P[0]), mul(L[1], P[1])), mul(L[2], P[2]))
    inc = [[i for i, P in enumerate(pts) if dot(L, P) == 0] for L in lines]
    def normalise(P):
        for k in (2, 1, 0):
            if P[k] != 0:
                inv = next(u for u in range(1, q) if mul(u, P[k]) == 1)
                return tuple(mul(inv, c) for c in P)
    return dict(q=q, n=n, gp=gp, mul=mul, pts=pts, idx=idx, inc=inc, normalise=normalise)


def groups(n, mmin):
    """cyclic subgroups of Z_n^2 of order m >= mmin, as exponent pairs (a, b) in Z_m with gcd(a, b, m) = 1,
    up to units of Z_m and the S_3 action on the triple {0, a, b} (translation + permutation)."""
    out = []
    for m in range(max(mmin, 2), n + 1):
        if n % m:
            continue
        units = [u for u in range(1, m) if math.gcd(u, m) == 1]
        seen = set()
        for a in range(m):
            for b in range(m):
                if math.gcd(math.gcd(a, b), m) != 1:
                    continue
                forms = []
                for (x, y) in ((a, b), (b, a), ((-a) % m, (b - a) % m), ((b - a) % m, (-a) % m),
                               ((-b) % m, (a - b) % m), ((a - b) % m, (-b) % m)):
                    for u in units:
                        forms.append(((u * x) % m, (u * y) % m))
                key = min(forms)
                if key in seen:
                    continue
                seen.add(key)
                out.append((m, key))
    return out


def homology_orders(m, a, b):
    return (math.gcd(a, m), math.gcd(b, m), math.gcd((a - b) % m, m))


def solve_group(F, m, a, b, Cmax, tlimit):
    n, gp, mul, pts, idx, inc, normalise = F['n'], F['gp'], F['mul'], F['pts'], F['idx'], F['inc'], F['normalise']
    step = n // m
    hx = gp[(step * a) % n]; hy = gp[(step * b) % n]
    def act(P):
        return normalise((mul(hx, P[0]), mul(hy, P[1]), P[2]))
    orb = [-1] * len(pts); norb = 0
    for i, P in enumerate(pts):
        if orb[i] >= 0:
            continue
        Q = P
        while True:
            j = idx[Q]
            if orb[j] >= 0:
                break
            orb[j] = norb
            Q = act(Q)
        norb += 1
    # line constraints: one per distinct orbit-count vector
    rows = {}
    for L in inc:
        cnt = {}
        for i in L:
            cnt[orb[i]] = cnt.get(orb[i], 0) + 1
        rows[tuple(sorted(cnt.items()))] = 1
    lb = max(4, max(homology_orders(m, a, b)))
    statuses = []
    if lb > Cmax:
        return norb, '>=%d' % lb, 'LemmaP'
    for C in range(4, Cmax + 1):
        if C < lb:
            statuses.append('%d:LemmaP' % C); continue
        md = cp_model.CpModel()
        xs = [md.NewBoolVar('o%d' % k) for k in range(norb)]
        for r in rows:
            e = sum(c * xs[o] for o, c in r)
            md.Add(e >= 1); md.Add(e <= C)
        sv = cp_model.CpSolver()
        sv.parameters.num_workers = 1
        sv.parameters.max_time_in_seconds = tlimit
        st = sv.Solve(md)
        name = sv.StatusName(st)
        statuses.append('%d:%s' % (C, name))
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            exact = all(s.split(':')[1] in ('INFEASIBLE', 'LemmaP') for s in statuses[:-1])
            return norb, ('C=%d' % C) if exact else ('<=%d' % C), ' '.join(statuses)
        if st != cp_model.INFEASIBLE:
            # unknown: keep going to find an upper bound
            continue
    first_unknown = next((int(s.split(':')[0]) for s in statuses if s.split(':')[1] == 'UNKNOWN'), Cmax + 1)
    return norb, '>=%d' % first_unknown, ' '.join(statuses)


if __name__ == '__main__':
    q, mmin, Cmax, tlimit = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    F = setup(q)
    for m, (a, b) in groups(F['n'], mmin):
        t0 = time.time()
        norb, res, st = solve_group(F, m, a, b, Cmax, tlimit)
        print('q=%d m=%d exps={0,%d,%d} homology=%s orbits=%d result=%s  [%s] %.1fs'
              % (q, m, a, b, homology_orders(m, a, b), norb, res, st, time.time() - t0), flush=True)
