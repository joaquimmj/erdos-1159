#!/usr/bin/env python3
"""Soundness test for R8 (--elz): for known minimal cap-4 sets (q = 7, 11) and sampled normal-form data
(P0, L0, L1, Q1, R, L2), take M1 = the tangent at Q1 whose normal form has lexmin Z; that normal form must
satisfy the CNF  gen2 build2(drop=pt,t4, l1=t, p0=M, l2=Z, out, dc, min, elz).  Also checks that the Z's over all
tangents M1 at Q1 are exactly the translates Z0 - c (the elation argument of NOTES.md R8)."""
import os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../src")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_cube import find_T, apply, load
from gen_cube import plane, cases
from gen2 import build2
from test2 import satisfied, RES

def run(p, fname, ntries, seed=2):
    S = set(load(RES + fname, p)); pts, idx, lines = plane(p)
    Lp = [set(pts[i] for i in L) for L in lines]; sec = lambda L: len(L & S)
    for P in sorted(S):
        if all(sec(L) >= 2 for L in Lp if P in L): S = S - {P}
    f = {P: sum(1 for L in Lp if P in L and sec(L) == 4) for P in S}
    k, s = max(f.values()), len(S)
    lo, hi = [c[2:] for c in cases(p) if c[:2] == (k, s)][0]
    rng = random.Random(seed); n = nrej = 0
    for _ in range(ntries):
        P0 = rng.choice([P for P in S if f[P] == k])
        L0 = rng.choice([L for L in Lp if P0 in L and sec(L) == 1])
        four = [L for L in Lp if P0 in L and sec(L) == 4]
        L1, L2 = rng.sample(four, 2)
        Q1, R = rng.sample(sorted(L1 & S - {P0}), 2)
        pick = lambda L, A: next(P for P in L if P != A)
        forms = []
        for M1 in [L for L in Lp if Q1 in L and sec(L) == 1]:
            T = find_T(p, pick(L0, P0), *[]) if False else find_T(p, P0, pick(L0, P0), Q1, R, pick(M1, Q1), pick(L2, P0))
            TS = {apply(T, P, p) for P in S}
            t = [P[2] for P in TS if P[:2] == (1, 0) and P[2] not in (0, 1)][0]
            M = tuple(m for m in range(2, p) if sum(1 for P in TS if P[:2] == (1, m)) == 3)
            Z = tuple(sorted(P[2] for P in TS if P[:2] == (1, 1) and P[2] != 0))
            forms.append(((t, M, Z), TS))
        assert len({kk[:2] for kk, _ in forms}) == 1
        Zs = {kk[2] for kk, _ in forms}; Z0 = min(Zs)
        assert all(any(tuple(sorted((z - c) % p for z in Z0)) == Z for c in range(p)) for Z in Zs)
        (t, M, Z), TS = min(forms, key=lambda x: x[0][2])
        cnf = build2(p, k, s, lo, hi, drop=('pt', 't4'), l1=t, p0=set(M), l2=set(Z), out=True, dc=True, mini=True, elz=True, size2=True)[2]
        assert satisfied(cnf, [P in TS for P in pts]), (t, M, Z)
        n += 1
        for (t2, M2, Z2), TS2 in forms:  # exactly one M1 choice survives: the non-lexmin Z's are rejected
            if Z2 != Z:
                c2 = build2(p, k, s, lo, hi, drop=('pt', 't4'), l1=t2, p0=set(M2), l2=set(Z2), elz=True)[2]
                assert not satisfied(c2, [P in TS2 for P in pts]), Z2
                nrej += 1
    print(f"q={p} {fname} k={k} s={s}: {n} lexmin-Z normal forms accepted by --elz --size2 CNF, {nrej} non-lexmin rejected")

if __name__ == "__main__":
    run(11, "q11_cap4.txt", 12)
    for fn in ("q7_cap4.txt", "test_sets/q7_cap4_k5_s16.txt", "test_sets/q7_cap4_k5_s17.txt"):
        run(7, fn, 12)
    print("test_elz passed")
