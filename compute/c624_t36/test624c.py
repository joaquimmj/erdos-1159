"""Encoding check of --ctan/--nonc on Klein's set (all points: v4 = 4, 4 tangents): ctan=4, nonc=0 accepted, ctan=5 rejected;
and on q7_cap4.txt with ctan = min tangents over (P0, L1, L2 points), nonc = #points with fewer tangents."""
import sys, os, itertools, random
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')); sys.path.insert(0, os.path.join(REPO, 'src'))
from test_cube import find_T, apply, satisfied, load
from gen_cube import plane
from gen624 import build
for p, fname in [(11, 'q11_cap4.txt'), (7, 'q7_cap4.txt')]:
    S = set(load(os.path.join(REPO, 'results', fname), p))
    pts, idx, lines = plane(p); Lp = [set(pts[i] for i in L) for L in lines]
    sec = lambda L: len(L & S)
    f = {P: sum(1 for L in Lp if P in L and sec(L) == 4) for P in S}
    tg = {P: sum(1 for L in Lp if P in L and sec(L) == 1) for P in S}
    k, s = max(f.values()), len(S); t4 = sum(sec(L) == 4 for L in Lp); D = k*s - 4*t4
    rnd = random.Random(5); n = 0
    for _ in range(400):
        P0 = rnd.choice([P for P in S if f[P] == k and tg[P]])
        four = [L for L in Lp if P0 in L and sec(L) == 4]; L1, L2 = rnd.sample(four, 2)
        Q1, R = rnd.sample(sorted((L1 & S) - {P0}), 2)
        L0 = rnd.choice([L for L in Lp if P0 in L and sec(L) == 1]); M1s = [L for L in Lp if Q1 in L and sec(L) == 1]
        if not M1s: continue
        M1 = rnd.choice(M1s)
        c = min(tg[P] for P in (L1 | L2) & S)
        nonc = sum(tg[P] < c for P in S)
        T = find_T(p, P0, next(P for P in L0 if P != P0), Q1, R, next(P for P in M1 if P != Q1), next(P for P in L2 if P != P0))
        xs = [P in {apply(T, P, p) for P in S} for P in pts]
        assert satisfied(build(p, k, s, D, 1, ctan=c, nonc=nonc)[2], xs)
        assert not satisfied(build(p, k, s, D, 1, ctan=c + 1, nonc=nonc)[2], xs)
        if nonc: assert not satisfied(build(p, k, s, D, 1, ctan=c, nonc=nonc - 1)[2], xs)
        n += 1
        if n == 6: break
    print(fname, n, 'normalisations: accepted with exact (ctan, nonc), rejected when tightened')
