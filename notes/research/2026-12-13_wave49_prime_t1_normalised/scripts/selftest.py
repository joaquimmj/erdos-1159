"""Self-tests of gowers_engine: FFT cube sums vs brute force (p = 3), pencil sum vs brute force over collapsed cubes."""
import itertools, numpy as np
from gowers_engine import cube_sum_2d, pencil_sum, n3_bruteforce
rng = np.random.default_rng(1)
for p in (3, 5):
    f = rng.standard_normal((p, p)); f -= f.mean()
    if p == 3:
        print('p=3 full: fft', cube_sum_2d(f, p), 'brute', n3_bruteforce(f))
    # brute pencil: cubes whose nonzero h's are pairwise parallel (span dim <= 1)
    pts = [(a, b) for a in range(p) for b in range(p)]
    def par(u, w):
        return (u[0] * w[1] - u[1] * w[0]) % p == 0
    tot = 0.0
    for x in pts:
        for H in itertools.product(pts, repeat=3):
            nz = [h for h in H if h != (0, 0)]
            if all(par(u, w) for u in nz for w in nz):
                pr = 1.0
                for e in itertools.product((0, 1), repeat=3):
                    pr *= f[(x[0] + sum(e[i]*H[i][0] for i in range(3))) % p, (x[1] + sum(e[i]*H[i][1] for i in range(3))) % p]
                tot += pr
    print('p=%d pencil: formula' % p, pencil_sum(f, p), 'brute', tot)
