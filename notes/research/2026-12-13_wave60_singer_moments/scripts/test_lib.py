import numpy as np, time
from singer_lib import prime_profile, pp_profile, window_divisors
# cross-check fast prime code against table code (q = p, r = 1): histograms must agree
for p in (67, 79, 211):
    for m in window_divisors(p, 0.3, 8):
        L1 = prime_profile(p, m); L2 = pp_profile(p, 1, m)
        h1 = np.bincount(L1); h2 = np.bincount(L2)
        d = (p*p+p+1)//m
        ac = [int(np.dot(L1, np.roll(L1, -h))) for h in range(1, min(m, 6))]
        print(p, m, 'sum', L1.sum(), 'hist equal', np.array_equal(h1, h2), 'autocorr', ac, 'd', d, 'sumL^2', int((L1*L1).sum()), 'q+d', p+d)
