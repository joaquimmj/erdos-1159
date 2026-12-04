#!/usr/bin/env python3
"""Input of tomod / tomo2d for case 6-27, t4 = 40 of PG(2,13) in the D-frame (DISPATCH.md):
L_inf = XY, slope 0 = X, slope 1 = Y (A-sizes {0^3, 1, 2^3, 3^6}), slopes 2..12 regular (A-size profiles
(n1,n3,n4) = (7,6,0), (8,3,2), (9,0,4)), vertical = D of type (9,1,0,4): columns of A-size 4 at x in F, 1 elsewhere,
F = orbit representative FI (0..6) of 4-subsets of GF(13) under x -> alpha x + gamma; |A| = 25;
slope S0 (default 2) normalised to its lex-min translate.   usage: in_d.py FI [S0]"""
import sys, itertools
p = 13
FREPS = [(0, 1, 2, 3), (0, 1, 2, 4), (0, 1, 2, 5), (0, 1, 2, 6), (0, 1, 3, 4), (0, 1, 3, 9), (0, 1, 3, 11)]
canon = lambda F: min(tuple(sorted((a * x + g) % p for x in F)) for a in range(1, p) for g in range(p))
assert sorted({canon(F) for F in itertools.combinations(range(p), 4)}) == FREPS     # the 7 orbits, one rep each
fi = int(sys.argv[1]); s0 = int(sys.argv[2]) if len(sys.argv) > 2 else 2
F = FREPS[fi]
print(p, 25); print(*[4 if x in F else 1 for x in range(p)]); print(s0)
XY = [(3, 1, 3, 6, 0)]                                      # counts of A-sizes 0..4
REG = [(0, 7, 0, 6, 0), (0, 8, 0, 3, 2), (0, 9, 0, 0, 4)]
for m in range(p):
    L = XY if m < 2 else REG
    print(len(L))
    for pr in L: print(*pr)
