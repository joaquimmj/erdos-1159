"""Sanity checks: planted conic/cubic recovery, char-3 examples, witness validity."""
import time, numpy as np
from common import *
rng = np.random.default_rng(5)
t=time.time()
F = GF(31)
S = random_set(F, 60, rng)
con = np.array([F.norm((x*x % 31, x, 1)) for x in range(31)] + [(1,0,0)])
S2 = np.unique(np.vstack([S, con]), axis=0)
print('planted conic p=31 s=%d' % len(S2), {k: v for k, v in run_cm(F, S2, 2, 0, 0).items() if k in ('maxany', 'maxstar', 'pencils', 'skipped')}, time.time()-t)
cub = np.array([F.norm((x, x**3 % 31, 1)) for x in range(31)] + [(0,1,0)])
S3 = np.unique(np.vstack([random_set(F, 60, rng), cub]), axis=0)
r = run_cm(F, S3, 3, 2, 20000)
print('planted cubic p=31 s=%d' % len(S3), r['maxany'], r['maxstar'], 'det95', detect_m(len(S3), 8, 20000), time.time()-t)
F27 = GF(3, 3)
TG = twograph(F27)
print('two-graph q=27 s', len(TG), 'loads', np.bincount(line_loads(F27, TG)))
for d in (2, 3):
    r = run_cm(F27, TG, d, 2, 20000)
    print(' d', d, r['maxany'], r['maxstar'], r['curve'])
F9 = GF(3, 2)
H = hermitian(F9); B = baer(F9)
print('q=9 hermitian', len(H), np.bincount(line_loads(F9, H)), 'baer', len(B), np.bincount(line_loads(F9, B)))
for nm, X in (('herm', H), ('baer', B)):
    for d in (2, 3, 4):
        r = run_cm(F9, X, d, 2 if d == 4 else 0, 20000)
        print(' ', nm, d, r['maxany'], r['maxstar'])
print(time.time()-t)
