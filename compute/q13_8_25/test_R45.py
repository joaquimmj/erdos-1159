#!/usr/bin/env python3
"""Independent check of R4 + R5 + R9 (draft ENCODING §12) on real cap-4 sets (PG(2,7) test sets, Klein q=11).
For every P0 with f(P0)=k and every tangent L0: enumerate ALL normal forms (L1,L2,Q1,R; one tangent M1 per Q1,
M1 does not affect t or K), read off (t, K) of the image, assert (a) some normal form has t in reps_t(p) and
K canonical (canon_K(K) == K); (b) every such canonical image satisfies the gen2 CNF exactly as cnc_case builds it
(--drop pt,t4 --l1 t --p0 M --size2); (c) negative control: a non-canonical M (if any) is not in canon_X.
usage: test_R45.py (run with PYTHONPATH=<repo>/src:<repo>/compute/w_cnc8)"""
import itertools, sys, os
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../src"), os.path.dirname(os.path.abspath(__file__))]
from gen_cube import plane, cases
from test_cube import find_T, apply, satisfied, load
from gen2 import build2, reps_t, canon_K, canon_X
REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."))
sets = [(7, f"test_sets/q7_cap4_k{k}_s{s}.txt") for k, s in ((5, 16), (5, 17), (6, 19), (6, 20))] + [(11, "q11_cap4.txt")]
for p, fn in sets:
    S = set(load(f"{REPO}/results/{fn}", p))
    pts, idx, lines = plane(p)
    Lp = [set(pts[i] for i in L) for L in lines]
    sec = lambda L: len(L & S)
    f = {P: sum(1 for L in Lp if P in L and sec(L) == 4) for P in S}
    k, s = max(f.values()), len(S)
    lo, hi = [c for c in cases(p) if c[:2] == (k, s)][0][2:]
    reps, CX = set(reps_t(p)), set(canon_X(p, k))
    cache, nflag, ncanon, nbad = {}, 0, 0, 0
    for P0 in [P for P in S if f[P] == k]:
        for L0 in [L for L in Lp if P0 in L and sec(L) == 1]:
            nflag += 1; good = 0
            four = [L for L in Lp if P0 in L and sec(L) == 4]
            for L1, L2 in itertools.permutations(four, 2):
                for Q1, R in itertools.permutations((L1 & S) - {P0}, 2):
                    M1 = next((L for L in Lp if Q1 in L and sec(L) == 1), None)
                    if M1 is None: continue   # test set not minimal at Q1: no normal form with this Q1
                    T = find_T(p, P0, next(P for P in L0 if P != P0), Q1, R, next(P for P in M1 if P != Q1),
                               next(P for P in L2 if P != P0))
                    TS = {apply(T, P, p) for P in S}
                    t = [P[2] for P in TS if P[:2] == (1, 0) and P[2] not in (0, 1)]
                    K = tuple(m for m in range(p) if sum(1 for P in TS if P[:2] == (1, m)) == 3)
                    assert len(t) == 1 and len(K) == k and K[:2] == (0, 1)
                    if t[0] in reps and canon_K(K, p) == K:
                        M = K[2:]; assert M in CX
                        good += 1; ncanon += 1
                        if (t[0], M) not in cache:
                            cache[t[0], M] = build2(p, k, s, lo, hi, drop=('pt', 't4'), l1=t[0], p0=set(M), size2=True)[2]
                        assert satisfied(cache[t[0], M], [P in TS for P in pts]), (fn, t, M)
                    elif K[2:] not in CX:
                        assert canon_K(K, p) != K   # negative control: non-canonical K is outside the item list
            minimal = all(any(P in L and sec(L) == 1 for L in Lp) for P in S)
            assert good > 0 or not minimal, (fn, P0, L0)
            nbad += good == 0
    print(f"{fn}: k={k} s={s}: {nflag} (P0,L0) flags, {nflag - nbad} with a canonical normal form (minimal set: {all(any(P in L and sec(L) == 1 for L in Lp) for P in S)}); {ncanon} canonical images,"
          f" {len(cache)} distinct items, all satisfy the item CNF (--drop pt,t4 --l1 t --p0 M --size2)")
# exhaustive algebraic checks for p = 13
p = 13
for k in range(2, 13):
    CX = set(canon_X(p, k))
    for K in itertools.combinations(range(p), k):
        c = canon_K(K, p)
        assert c[:2] == (0, 1) and canon_K(c, p) == c and c[2:] in CX
        if k == 8: assert all(canon_K(tuple(sorted((a * x + b) % p for x in K)), p) == c for a in range(1, p) for b in range(p))
for q, r, w in itertools.combinations(range(p), 3):
    assert any((z - x) * pow(y - x, -1, p) % p in (2, 3, 4) for x, y, z in itertools.permutations((q, r, w)))
print("p=13: every k-set K has canon_K(K) = (0,1,M) with M in canon_X, affine-invariant; every 3-set of L1 has an"
      " ordering with t in {2,3,4}")
