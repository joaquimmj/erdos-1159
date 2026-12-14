"""(i) max |S cap conic| by random 5-point interpolation; (ii) near-Steiner statistics;
(iii) cusp_trace inequality (8) and the degeneration of E_t / H_t in characteristic 3."""
import json, random, sys
import numpy as np
from qsets import build

def conic_through(F, pts5):
    # rows: monomials x^2, y^2, z^2, xy, xz, yz ; solve 5x6 homogeneous system
    rows = []
    for (x, y, z) in pts5:
        rows.append([F.m(x, x), F.m(y, y), F.m(z, z), F.m(x, y), F.m(x, z), F.m(y, z)])
    A = [r[:] for r in rows]; piv = []; r = 0
    for c in range(6):
        pr = next((i for i in range(r, 5) if A[i][c]), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        iv = int(F.inv[A[r][c]]); A[r] = [F.m(iv, v) for v in A[r]]
        for i in range(5):
            if i != r and A[i][c]:
                f = A[i][c]; A[i] = [F.s(A[i][k], F.m(f, A[r][k])) for k in range(6)]
        piv.append(c); r += 1
        if r == 5:
            break
    free = [c for c in range(6) if c not in piv]
    if len(free) != 1:
        return None  # degenerate configuration (not a unique conic)
    fc = free[0]; sol = [0] * 6; sol[fc] = 1
    for i, c in enumerate(piv):
        sol[c] = int(F.neg[A[i][fc]])
    return sol

def on_conic(F, sol, P):
    x, y, z = P
    mons = [F.m(x, x), F.m(y, y), F.m(z, z), F.m(x, y), F.m(x, z), F.m(y, z)]
    acc = 0
    for a, b in zip(sol, mons):
        acc = F.a(acc, F.m(a, b))
    return acc == 0

def max_conic(F, PL, S, trials, rng):
    best = 0
    pts = [PL.pts[i] for i in S]
    for _ in range(trials):
        sol = conic_through(F, rng.sample(pts, 5))
        if sol is None:
            continue
        c = sum(on_conic(F, sol, P) for P in pts)
        best = max(best, c)
    return best

if __name__ == '__main__':
    rng = random.Random(3)
    res = {}
    for (r, t, tr) in [(3, 3, 3000), (4, 3, 600), (5, 9, 150)]:
        F, PL, nu, g1, g2, cusp, S = build(3, r, t)
        q = F.q
        mc = max_conic(F, PL, S, tr, rng)
        # near-Steiner: R = S minus graph1 minus cusp; pairs of R on lines with exactly 3 R-points
        Rs = [v for v in S if v not in set(g1) and v != cusp]
        lines = {}
        for i in range(len(Rs)):
            for j in range(i + 1, len(Rs)):
                L = PL.line_through(PL.pts[Rs[i]], PL.pts[Rs[j]])
                lines.setdefault(L, set()).update((i, j))
        npairs = len(Rs) * (len(Rs) - 1) // 2
        on3 = sum(3 for L, s in lines.items() if len(s) == 3)
        res[f'q{q}_t{t}'] = dict(max_conic_sampled=mc, bezout_bound=2 * 2 * t + 1, n=len(S),
                                 R=len(Rs), frac_R_pairs_on_exact_R_triples=on3 / npairs)
        print(res[f'q{q}_t{t}']); sys.stdout.flush()
    # cusp_trace section 3/5 in characteristic 3 at q = 27, t = nu = -1
    F, PL, nu, g1, g2, cusp, S = build(3, 3, 3)
    t = nu
    four = F.a(F.a(1, 1), F.a(1, 1)); tw7 = 0
    for _ in range(27):
        tw7 = F.a(tw7, 1)
    neg = 0; sqH = set()
    for z in range(1, 27):
        u = F.a(F.a(1, z), F.m(z, z))
        H = F.s(F.m(F.m(four, t), F.pw(u, 3)), F.m(tw7, F.m(F.m(z, z), F.m(F.a(1, z), F.a(1, z)))))
        if H and not F.is_sq(H):
            neg += 1
    # Delta_t(m) = 4m^3 - 27(t-m)^2 equals m^3 in characteristic 3
    deg = all(F.s(F.m(four, F.pw(m, 3)), F.m(tw7, F.pw(F.s(t, m), 2))) == F.pw(m, 3) for m in range(27))
    res['cusp_trace_q27'] = dict(neg_char_count=neg, bound_8=(28 + 4 * 27 ** 0.5) / 2,
                                 Delta_equals_m_cubed=deg, value_27_in_F27=tw7)
    print(res['cusp_trace_q27'])
    json.dump(res, open('out/misc.json', 'w'), indent=1)
