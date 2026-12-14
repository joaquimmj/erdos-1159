"""Stress test of Conjecture J (all patterns, j = 3 and sampled j = 4) and of its diagonal form J^(0)
(single class, j = 3..6, and max L) in the window lambda = (p+1)/m in [0.5, 6], primes 10^3..10^5.
Usage: python3 stress.py OUTFILE [seed]"""
import sys, time, math
import numpy as np
from sympy import primerange
from singer_lib import prime_profile, window_divisors

out = open(sys.argv[1], 'w')
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
rng = np.random.default_rng(seed)

def ff(x, j):
    r = np.ones_like(x, dtype=float)
    for i in range(j):
        r *= (x - i)
    return r

def pois_var_ff(lam, j):
    e2 = sum(math.comb(j, k) ** 2 * math.factorial(k) * lam ** (2 * j - k) for k in range(j + 1))
    return e2 - lam ** (2 * j)

def pois_tail(lam, k):
    s = 0.0; t = math.exp(-lam)
    for i in range(k):
        s += t; t *= lam / (i + 1)
    return max(0.0, 1 - s)

def j3_rows(L, rows):
    m = len(L)
    FL = np.fft.fft(L.astype(float))
    res = []
    for h1 in rows:
        A = L * np.roll(L, -h1)
        C = np.real(np.fft.ifft(np.conj(np.fft.fft(A.astype(float))) * FL))  # C[h2] = sum_c A(c) L(c+h2)
        C = np.rint(C)
        mask = np.ones(m, bool); mask[0] = False; mask[h1] = False
        res.append(C[mask])
    return np.concatenate(res)

def j4_rows(L, pairs):
    m = len(L)
    FL = np.fft.fft(L.astype(float))
    res = []
    for h1, h2 in pairs:
        A = L * np.roll(L, -h1) * np.roll(L, -h2)
        C = np.rint(np.real(np.fft.ifft(np.conj(np.fft.fft(A.astype(float))) * FL)))
        mask = np.ones(m, bool); mask[[0, h1, h2]] = False
        res.append(C[mask])
    return np.concatenate(res)

primes = list(primerange(1000, 100001))
# sample: every 40th prime, all window divisors
sel = primes[::40]
hdr = ('p m d lam maxL kstar Z3/main Z4/main Z5/main Z6/main z3 z4 z5 z6 '
       'J3_npat J3_full J3_maxdev/main J3_maxdev/(sqrt(main)*sqrt(2lnN)) J3_rms/sqrt(main) '
       'J4_npat J4_maxdev/main J4_maxdev/(sqrt(main)*sqrt(2lnN)) secs')
out.write('# ' + hdr + '\n')
t0 = time.time()
for p in sel:
    for m in window_divisors(p, 0.5, 6.0):
        t1 = time.time()
        q = p; N = q * q + q + 1; d = N // m; lam = (q + 1) / m
        L = prime_profile(p, m)
        assert L.sum() == q + 1
        maxL = int(L.max())
        kstar = max(k for k in range(1, 60) if m * pois_tail(lam, k) >= 1.0)
        zs, rs = [], []
        for j in (3, 4, 5, 6):
            Z = ff(L, j).sum()
            main = math.prod(q + 1 - i for i in range(j)) / m ** (j - 1)
            rs.append(Z / main)
            zs.append((Z - main) / math.sqrt(m * pois_var_ff(lam, j)))
        # J3
        full = m <= 2500
        rows = np.arange(1, m) if full else rng.choice(np.arange(1, m), size=300, replace=False)
        C3 = j3_rows(L, rows)
        main3 = (q + 1) * q * (q - 1) / m ** 2
        dev3 = C3 - main3
        n3 = len(C3)
        r3 = [np.abs(dev3).max() / main3, np.abs(dev3).max() / math.sqrt(main3 * 2 * math.log(n3)),
              math.sqrt((dev3 ** 2).mean() / main3)]
        # J4 sampled
        pairs = []
        while len(pairs) < 60:
            h1, h2 = rng.integers(1, m, 2)
            if h1 != h2:
                pairs.append((int(h1), int(h2)))
        C4 = j4_rows(L, pairs)
        main4 = (q + 1) * q * (q - 1) * (q - 2) / m ** 3
        dev4 = C4 - main4
        n4 = len(C4)
        r4 = [np.abs(dev4).max() / main4, np.abs(dev4).max() / math.sqrt(main4 * 2 * math.log(n4))]
        line = [p, m, d, round(lam, 3), maxL, kstar] + [round(x, 4) for x in rs] + [round(x, 3) for x in zs] + \
               [n3, int(full)] + [round(x, 4) for x in r3] + [n4] + [round(x, 4) for x in r4] + [round(time.time() - t1, 1)]
        out.write(' '.join(map(str, line)) + '\n'); out.flush()
out.write('# total secs %.0f\n' % (time.time() - t0))
