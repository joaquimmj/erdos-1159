"""Controls: small primes and q = 9, 27, 81, 243 (characteristic 3).
For every m | N with lambda = (q+1)/m in [0.3, 8]: max L, Poisson k*, diagonal ratios Z_j/main (j = 3..5),
full J_3 maximum over all generic patterns (max|dev|/main and Gaussian-normalised), and the
Frobenius-multiplier check L(p c) = L(c) on the trace-zero line."""
import math, sys
import numpy as np
from sympy import factorint
from singer_lib import pp_profile, window_divisors

def pois_tail(lam, k):
    s = 0.0; t = math.exp(-lam)
    for i in range(k):
        s += t; t *= lam / (i + 1)
    return max(0.0, 1 - s)

def ff(x, j):
    r = np.ones_like(x, dtype=float)
    for i in range(j): r *= (x - i)
    return r

def j3_all(L):
    m = len(L); FL = np.fft.fft(L.astype(float)); best = 0.0; s2 = 0.0; n = 0
    for h1 in range(1, m):
        A = L * np.roll(L, -h1)
        C = np.rint(np.real(np.fft.ifft(np.conj(np.fft.fft(A.astype(float))) * FL)))
        mask = np.ones(m, bool); mask[0] = False; mask[h1] = False
        yield C[mask]

print('# q p r m d lam maxL kstar Z3/main Z4/main Z5/main J3_maxdev/main J3_max/(sqrt(main)sqrt(2lnN)) frob_ok')
cases = [(p, 1) for p in (7, 11, 13, 29, 37, 61, 67, 79, 211, 373)] + [(3, 2), (3, 3), (3, 4), (3, 5)]
for p, r in cases:
    q = p ** r; N = q * q + q + 1
    ms = window_divisors(p, 0.3, 8.0, q=q)
    if not ms:
        print(q, p, r, '-- no divisor m of N = %d with lambda in [0.3,8]; factorisation %s' % (N, dict(factorint(N))))
        continue
    for m in ms:
        L = pp_profile(p, r, m)
        d = N // m; lam = (q + 1) / m
        kstar = max([k for k in range(1, 60) if m * pois_tail(lam, k) >= 1.0] or [0])
        rs = []
        for j in (3, 4, 5):
            main = math.prod(q + 1 - i for i in range(j)) / m ** (j - 1)
            rs.append(ff(L, j).sum() / main)
        main3 = (q + 1) * q * (q - 1) / m ** 2
        mx = 0.0; n = 0
        for row in j3_all(L):
            mx = max(mx, np.abs(row - main3).max()); n += len(row)
        frob = all(L[(p * c) % m] == L[c] for c in range(m))
        print(q, p, r, m, d, round(lam, 3), int(L.max()), kstar, *[round(x, 3) for x in rs],
              round(mx / main3, 3), round(mx / math.sqrt(main3 * 2 * math.log(max(n, 2))), 3), frob)
    sys.stdout.flush()
