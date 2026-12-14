#!/usr/bin/env python3
"""Theorem S1 constants: lower bound on the zero-load probability from r Poisson factorial moments.

If the generic-line loads L of an H-invariant set S'' have factorial moments M_i = mu^i + o(1), i <= r,
then (Bonferroni, J odd <= r)  P(L = 0) >= sum_{i<=J} (-1)^i M_i / i!  - o(1).
z_r(mu) := max_{J odd <= r} sum_{i<=J} (-mu)^i / i!.   (If z_r(mu) <= 0 the bound is empty.)
A set S blocking every generic line then needs |S \\ S''| >= (z_r(mu) - o(1)) (p - 1)  (each point is on
at most p - 1 generic lines).  Prints z_r(mu)/e^{-mu} and z_r(mu) for mu = K = 1..8 and r = 3..41,
and the least r with z_r(K) >= e^{-K}/2.
Also Z_r(K) := min_{0 <= mu <= K} z_r(mu) (grid of 2000 points), the constant used in Theorem S1.
"""
import math
print('K  e^-K     least r with z_r>=e^-K/2   z_r(K) for r = 5, 9, 15, 21, 31')
for K in range(1, 9):
    def z(r):
        best = -1e9
        for J in range(1, r + 1, 2):
            best = max(best, sum((-K) ** i / math.factorial(i) for i in range(J + 1)))
        return best
    rmin = next(r for r in range(1, 200) if z(r) >= math.exp(-K) / 2)
    print('%d  %.4f   %3d   (e^2 K = %.1f)   %s' % (K, math.exp(-K), rmin, math.e ** 2 * K,
          '  '.join('%.3g' % z(r) for r in (5, 9, 15, 21, 31))))

print()
print('Z_r(K) = min over mu in [0,K] of z_r(mu):   K: r -> Z_r(K)')
def zmu(r, mu):
    return max(sum((-mu) ** i / math.factorial(i) for i in range(J + 1)) for J in range(1, r + 1, 2))
for K in (1, 2, 3, 4, 5, 6):
    row = []
    for r in (5, 7, 9, 11, 13, 15, 17, 21, 25, 31):
        Z = min(zmu(r, K * k / 2000) for k in range(2001))
        row.append('r=%d:%.4g' % (r, Z))
    print('K=%d  ' % K + '  '.join(row))
