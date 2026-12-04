"""Soundness test of gen624.py: every sampled normalisation (gen_cube/ENCODING.md §5) of a real cap-4 set must satisfy
the CNF with D = k s - 4 t4 (exact deficit), tan = min #tangents over S, the actual l1 / p0 split, and v3 = actual range."""
import sys, os, itertools, random
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')); sys.path.insert(0, os.path.join(REPO, 'src'))
from test_cube import find_T, apply, satisfied, load
from gen_cube import plane
from gen624 import build

def run(p, fname, nsamp=12, seed=1):
    S = set(load(os.path.join(REPO, 'results', fname), p))
    pts, idx, lines = plane(p); Lp = [set(pts[i] for i in L) for L in lines]
    sec = lambda L: len(L & S)
    f = {P: sum(1 for L in Lp if P in L and sec(L) == 4) for P in S}
    tg = {P: sum(1 for L in Lp if P in L and sec(L) == 1) for P in S}
    v3 = {P: sum(1 for L in Lp if P in L and sec(L) == 3) for P in S}
    k, s = max(f.values()), len(S); t4 = sum(sec(L) == 4 for L in Lp); D = k*s - 4*t4
    tan = min(tg.values())
    print(f'{fname}: p={p} s={s} k={k} t4={t4} D={D} min tangents={tan} v3 range={min(v3.values())}-{max(v3.values())}')
    rnd = random.Random(seed); cnt = 0; tries = 0
    choices = []
    for P0 in S:
        if f[P0] != k or tg[P0] == 0: continue
        four = [L for L in Lp if P0 in L and sec(L) == 4]
        for L0 in [L for L in Lp if P0 in L and sec(L) == 1]:
            for L1, L2 in itertools.permutations(four, 2):
                for Q1 in (L1 & S) - {P0}:
                    for R in (L1 & S) - {P0, Q1}:
                        for M1 in [L for L in Lp if Q1 in L and sec(L) == 1]:
                            choices.append((P0, L0, L1, L2, Q1, R, M1))
    cache = {}
    for (P0, L0, L1, L2, Q1, R, M1) in rnd.sample(choices, min(nsamp, len(choices))):
        T = find_T(p, P0, next(P for P in L0 if P != P0), Q1, R, next(P for P in M1 if P != Q1), next(P for P in L2 if P != P0))
        TS = {apply(T, P, p) for P in S}; xs = [P in TS for P in pts]
        t = next(P[2] for P in TS if P[1] == 0 and P[0] == 1 and P[2] not in (0, 1))
        M = frozenset(m for m in range(2, p) if sum(1 for P in TS if P[0] == 1 and P[1] == m) + 1 == 4)
        for key in [(None, None), (t, M)]:
            if key not in cache: cache[key] = build(p, k, s, D, tan, key[0], set(key[1]) if key[1] else None, (min(v3.values()), max(v3.values())))[2]
            assert satisfied(cache[key], xs), (fname, key)
        # tighter D must reject when D > 0 (test is not vacuous)
        if D > 0:
            assert not satisfied(build(p, k, s, D - 1, tan, t, set(M))[2], xs)
        assert not satisfied(build(p, k, s, D, tan + 1, t, set(M))[2], xs)
        cnt += 1
    print(f'  {cnt} normalisations accepted; tighter D / tan rejected')

if __name__ == '__main__':
    run(11, 'q11_cap4.txt')
    for f in ['q7_cap4.txt', 'test_sets/q7_cap4_k5_s16.txt', 'test_sets/q7_cap4_k5_s17.txt', 'test_sets/q7_cap4_k6_s19.txt', 'test_sets/q7_cap4_k6_s20.txt']:
        run(7, f)
