"""Validate the exact engine against W44 numbers (q=27 two-graph N3 = 4.080, N4 = 8.467 (review, exact);
p=11 cap4 N3 = 4.255, N4 = 5.57 (review, exact)) and against a brute-force definition on a tiny group."""
import itertools, time, numpy as np
from common import *

def brute(f, p, n, d):
    f = f - f.mean(); G = f.size
    shp = (p,) * n
    A = f.reshape(shp[::-1]).T  # index tuple (digit0, digit1, ...)
    def sh(a, h):
        return np.roll(a, [-x for x in h], axis=tuple(range(n)))
    tot = 0.0
    hs = list(itertools.product(range(p), repeat=n))
    for H in itertools.product(hs, repeat=d):
        g = np.ones(shp)
        for om in itertools.product((0, 1), repeat=d):
            t = tuple(sum(om[i] * H[i][k] for i in range(d)) % p for k in range(n))
            g = g * sh(A, t)
        tot += g.mean()
    return tot / len(hs) ** d

rng = np.random.default_rng(1)
f = rng.standard_normal(9)
for d in (3, 4):
    b = brute(f, 3, 2, d)
    S, _ = gowers_sum(f - f.mean(), 3, 2, d)
    print('tiny Z3^2 d', d, 'brute', b, 'engine', S / 9 ** (d - 2) / 9 ** 4)
f = rng.standard_normal(25)
b = brute(f, 5, 2, 4); S, _ = gowers_sum(f - f.mean(), 5, 2, 4)
print('tiny Z5^2 d 4 brute', b, 'engine', S / 25 ** 2 / 25 ** 4)
S5, _ = gowers_sum(f - f.mean(), 5, 2, 5)
print('Z5^2 d5 engine', S5 / 25 ** 3 / 25 ** 4)

F = GF(3, 3); q = F.q
pts = [(x, F.pw(x, 3)) for x in range(q)] + [(x, int(F.neg[F.pw(x, 3)])) for x in range(1, q)]
h = dual_load(F, pts)
f = to_group(h)
for d in (3, 4):
    t = time.time(); print('q27 two-graph N%d' % d, N_d(f, 3, 6, d)[0], '%.1fs' % (time.time() - t))
F = GF(11)
pts, inf, vinf = set_from_triples(F, read_triples(os.path.join(REPO, 'results/q11_cap4.txt')))
print('p11 loads', projective_loads_ok(F, pts, inf, vinf, 1, 4))
f = to_group(dual_load(F, pts, inf))
for d in (3, 4, 5):
    t = time.time(); print('p11 cap4 N%d' % d, N_d(f, 11, 2, d)[0], '%.1fs' % (time.time() - t))
