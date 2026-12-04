"""--pencil encoding check: normalised images of Klein's set (q=11) and q7_cap4.txt satisfy the CNF with their actual
pencil at P0 and violate it when two slopes of different line sizes are swapped."""
import sys, os, random
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')); sys.path.insert(0, os.path.join(REPO, 'src'))
from test_cube import find_T, apply, satisfied, load
from gen_cube import plane
from gen624 import build
for p, fname in [(11, 'q11_cap4.txt'), (7, 'q7_cap4.txt')]:
    S = set(load(os.path.join(REPO, 'results', fname), p)); pts, idx, lines = plane(p); Lp = [set(pts[i] for i in L) for L in lines]
    sec = lambda L: len(L & S); f = {P: sum(1 for L in Lp if P in L and sec(L) == 4) for P in S}; k, s = max(f.values()), len(S)
    rnd = random.Random(3); n = 0
    while n < 5:
        P0 = rnd.choice([P for P in S if f[P] == k]); four = [L for L in Lp if P0 in L and sec(L) == 4]; L1, L2 = rnd.sample(four, 2)
        Q1, R = rnd.sample(sorted((L1 & S) - {P0}), 2); tg = [L for L in Lp if P0 in L and sec(L) == 1]; M1s = [L for L in Lp if Q1 in L and sec(L) == 1]
        if not tg or not M1s: continue
        L0, M1 = rnd.choice(tg), rnd.choice(M1s)
        T = find_T(p, P0, next(P for P in L0 if P != P0), Q1, R, next(P for P in M1 if P != Q1), next(P for P in L2 if P != P0))
        TS = {apply(T, P, p) for P in S}; xs = [P in TS for P in pts]
        pen = {m: 1 + sum(1 for P in TS if P[0] == 1 and P[1] == m) for m in range(p)}  # line y = m x: P0 + points (1, m, z)
        assert pen[0] == pen[1] == 4
        assert satisfied(build(p, k, s, None, 1, pencil=pen)[2], xs)
        a, b = next((a, b) for a in range(2, p) for b in range(2, p) if pen[a] != pen[b])
        bad = dict(pen); bad[a], bad[b] = pen[b], pen[a]
        assert not satisfied(build(p, k, s, None, 1, pencil=bad)[2], xs)
        n += 1
    print(fname, n, 'ok')
