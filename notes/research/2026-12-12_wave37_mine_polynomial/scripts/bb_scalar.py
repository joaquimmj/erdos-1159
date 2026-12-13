#!/usr/bin/env python3
"""Size-only content of the characteristic-0 (root-of-unity) Redei polynomial of Ball-Blokhuis.

For an affine set S' of n points in AG(2,p), p prime, with at most C points on every line,
f(T,x) = prod_{s in S'} (T - eta^{x.s}) divides (T^p - 1)^C for every x != 0, so the power-series
coefficients c_m(x) of (T^p-1)^C / f(T,x) vanish for m > Cp - n.  c_m(x) is an integer
combination of characters of F_p^2, hence p^2 divides c_m(0) = [T^m] (T^p-1)^C (T-1)^(-n).
This script lists, for each (p, C), the sizes n in [1, Cp] for which some m in (Cp-n, Cp-n+M]
violates p^2 | c_m(0), i.e. the sizes this scalar criterion excludes.
Usage: python3 bb_scalar.py p1,p2,... C1,C2,... [M]
"""
import sys
from math import comb

def coef(p, C, n, m):
    # [T^m] (T^p - 1)^C * (T - 1)^(-n);  (T-1)^(-n) = (-1)^n sum_j comb(n+j-1, j) T^j
    tot = 0
    for i in range(C + 1):
        j = m - i * p
        if j < 0:
            break
        tot += comb(C, i) * (-1) ** (C - i) * comb(n + j - 1, j)
    return (-1) ** n * tot

ps = [int(a) for a in sys.argv[1].split(",")]
Cs = [int(a) for a in sys.argv[2].split(",")]
for p in ps:
    M = int(sys.argv[3]) if len(sys.argv) > 3 else 3 * p * p
    for C in Cs:
        bad = [n for n in range(1, C * p + 1)
               if any(coef(p, C, n, m) % (p * p) for m in range(C * p - n + 1, C * p - n + 1 + M))]
        lo = min(bad) if bad else None
        print("p=%d C=%d: excluded sizes n: %s  (first excluded %s; (C-1)p+1 = %d; all n <= (C-1)p+1 pass: %s)"
              % (p, C, ("%d..%d (%d values)" % (min(bad), max(bad), len(bad))) if bad else "none", lo,
                 (C - 1) * p + 1, all(n > (C - 1) * p + 1 for n in bad)))
