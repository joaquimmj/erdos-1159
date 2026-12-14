"""Exact Parseval identity for the i-point class-pattern counts F_i(h) = sum_c prod_l L(c + h_l), h_1 = 0:
sum_{h in Z_m^{i-1}} F_i(h)^2 = m^{-(i-1)} sum_s C(i,s) (q+1)^{2s} q^{i-s} A_{i-s},
A_n = #{u in (Z_m minus 0)^n : sum u = 0} = ((m-1)^n + (-1)^n (m-1))/m.
The s = 0 term is the generic (all frequencies nonzero) part, i.e. sum_h dev_i(h)^2."""
import math, itertools
import numpy as np
from fractions import Fraction
from singer_lib import prime_profile, window_divisors

def A(n, m):
    return ((m - 1) ** n + (-1) ** n * (m - 1)) // m

for p, m in ((67, 31), (79, 43), (211, 111), (29, 13), (37, 67)):
    if (p * p + p + 1) % m: continue
    q = p; L = prime_profile(p, m)
    for i in (3, 4, 5):
        if m ** (i - 1) > 3e6: continue
        # brute force over h in Z_m^{i-1} using FFT on the last coordinate
        FL = np.fft.fft(L.astype(float)); tot = 0
        for hs in itertools.product(range(m), repeat=i - 2):
            B = L.copy()
            for h in hs: B = B * np.roll(L, -h)
            C = np.rint(np.real(np.fft.ifft(np.conj(np.fft.fft(B.astype(float))) * FL))).astype(np.int64)
            tot += int((C * C).sum())
        rhs = Fraction(sum(math.comb(i, s) * (q + 1) ** (2 * s) * q ** (i - s) * A(i - s, m) for s in range(i + 1)), m ** (i - 1))
        gen = Fraction(q ** i * A(i, m), m ** (i - 1))
        print('p=%d m=%d i=%d  lhs=%d  rhs=%s  equal=%s  generic part=%.1f  generic/#patterns=%.2f  main=%.2f' % (
            p, m, i, tot, rhs, tot == rhs, float(gen), float(gen) / m ** (i - 1), math.prod(q + 1 - k for k in range(i)) / m ** (i - 1)))
