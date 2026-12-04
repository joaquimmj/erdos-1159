#!/usr/bin/env python3
"""Soundness test of gen_opb.py on real cap-4 sets (Klein 21-set of PG(2,11), cap-4 sets of PG(2,7)).
1. For sampled admissible normalisations (as in src/test_cube.py test_combined, t mapped to its representative):
   the image satisfies the plain OPB as run (--drop pt,t4 + l1/p0/l2), the full plain OPB (no drop), the --ext OPB
   (full and with --t4 = actual t4), and exactly one --t4 subcase of the window.
2. Transcription check: for the images and for perturbed images (1-3 points flipped), the plain OPB (no drop, no split)
   and gen_cube's CNF (no drop, no split) agree on every x-assignment (y defined by |L∩S| = 4).
"""
import itertools, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../src"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_cube import plane, norm, cases, build
from test_cube import find_T, apply, load, satisfied
from gen_opb import build_opb, assignment, check

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../..")

def run(p, fname, cap):
    S = set(load(f"{R}/{fname}", p))
    pts, idx, lines = plane(p)
    Lp = [set(pts[i] for i in L) for L in lines]
    sec = lambda L: len(L & S)
    assert all(1 <= sec(L) <= 4 for L in Lp)
    f = {P: sum(1 for L in Lp if P in L and sec(L) == 4) for P in S}
    k, s = max(f.values()), len(S)
    minimal = all(any(P in L and sec(L) == 1 for L in Lp) for P in S)
    t4 = sum(sec(L) == 4 for L in Lp)
    _, _, lo, hi = [c for c in cases(p) if c[:2] == (k, s)][0]
    def key(TS):
        t = [P[2] for P in TS if P[:2] == (1, 0) and P[2] not in (0, 1)]
        M = tuple(m for m in range(2, p) if sum(1 for P in TS if P[:2] == (1, m)) == 3)
        Z = tuple(sorted(P[2] for P in TS if P[:2] == (1, 1) and P[2] != 0))
        return t[0], M, Z
    choices = [(P0, L0, L1, L2, Q1, Rr, M1) for P0 in S if f[P0] == k
               for L0 in Lp if P0 in L0 and sec(L0) == 1
               for L1, L2 in itertools.permutations([L for L in Lp if P0 in L and sec(L) == 4], 2)
               for Q1 in (L1 & S) - {P0} for Rr in (L1 & S) - {P0, Q1}
               for M1 in Lp if Q1 in M1 and sec(M1) == 1]
    random.seed(7); random.shuffle(choices)
    full_plain = build_opb(p, k, s, lo, hi)
    full_ext = build_opb(p, k, s, lo, hi, ext=True)
    cnf_full = build(p, k, s, lo, hi)[2]
    cache = {}
    n = agree = 0
    for P0, L0, L1, L2, Q1, Rr, M1 in choices[:cap]:
        T = find_T(p, P0, next(P for P in L0 if P != P0), Q1, Rr, next(P for P in M1 if P != Q1),
                   next(P for P in L2 if P != P0))
        TS = {apply(T, P, p) for P in S}
        t, M, Zs = key(TS)
        rep = min(t, pow(t, -1, p))
        if t != rep:
            c = pow(t, -1, p)
            TS = {norm((P[0], P[1], P[2] * c), p) for P in TS}
            t, M, Zs = key(TS)
        for name, (pp, ll, nv, cons, Z) in [("full_plain", full_plain), ("full_ext", full_ext)]:
            if not minimal: continue  # pt lower bound and T3 use minimality
            assert check(cons, assignment(pp, ll, Z, TS)), name
        if (t, M, Zs) not in cache:
            cache[t, M, Zs] = [build_opb(p, k, s, lo, hi, drop=('pt', 't4'), l1=t, p0=set(M), l2=set(Zs)),
                               [build_opb(p, k, s, lo, hi, drop=('pt',), l1=t, p0=set(M), l2=set(Zs), t4=v, ext=True, e2=True, lem=True)
                                for v in range(lo, hi + 1)]]
        run_plain, per_t4 = cache[t, M, Zs]
        assert check(run_plain[3], assignment(run_plain[0], run_plain[1], run_plain[4], TS))
        if minimal:
            hits = [v for v, b in zip(range(lo, hi + 1), per_t4) if check(b[3], assignment(b[0], b[1], b[4], TS))]
            assert hits == [t4], hits
        # transcription check against the CNF, on the image and on perturbations
        for flips in (0, 1, 2, 3):
            U = set(TS)
            for P in random.sample(pts, flips): U ^= {P}
            xs = [P in U for P in pts]
            a = check(full_plain[3], assignment(full_plain[0], full_plain[1], full_plain[4], U))
            b = satisfied(cnf_full, xs)
            assert a == b, (flips, a, b)
            agree += a
        n += 1
    print(f"q={p} {fname}: k={k} s={s} t4={t4} minimal={minimal}: {n}/{len(choices)} normalisations OK "
          f"({agree} accepted assignments incl. perturbations, CNF and OPB agree on all {4*n})")

if __name__ == "__main__":
    run(11, "q11_cap4.txt", 30)
    for f in ("q7_cap4.txt", "test_sets/q7_cap4_k5_s16.txt", "test_sets/q7_cap4_k5_s17.txt",
              "test_sets/q7_cap4_k6_s19.txt", "test_sets/q7_cap4_k6_s20.txt"):
        run(7, f, 40)
    print("opb tests passed")
