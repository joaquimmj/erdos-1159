#!/usr/bin/env python3
"""Independent line-load checker (wave-50 deepen).  Written from scratch with numpy; imports nothing from the repo.
Lines of PG(2,p) are enumerated as the p^2+p+1 normalised dual triples (1,b,c), (0,1,c), (0,0,1); a point X lies on
line L iff L.X = 0 mod p.  Reports |S| (distinct projective points), histogram, OK/FAIL for loads in [1, C].
usage: check_indep.py file p C"""
import sys
import numpy as np
fn, p, C = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
raw = np.array([[int(t) for t in l.split()] for l in open(fn) if l.strip() and not l.lstrip().startswith('#')],
               dtype=np.int64) % p
# normalise projectively: divide by first nonzero coordinate
def normrow(v):
    for x in v:
        if x: inv = pow(int(x), p - 2, p); return tuple(int(y) * inv % p for y in v)
    raise SystemExit('zero point')
S = sorted(set(normrow(v) for v in raw))
assert len(S) == len(raw), 'duplicate points in file'
P = np.array(S, dtype=np.int64)
b, c = np.meshgrid(np.arange(p), np.arange(p), indexing='ij')
L = np.concatenate([np.stack([np.ones(p * p, np.int64), b.ravel(), c.ravel()], 1),
                    np.stack([np.zeros(p, np.int64), np.ones(p, np.int64), np.arange(p)], 1),
                    np.array([[0, 0, 1]], np.int64)])
assert len(L) == p * p + p + 1
load = np.zeros(len(L), np.int64)
for i in range(0, len(P), 64):
    load += ((L @ P[i:i + 64].T) % p == 0).sum(1)
h = dict(zip(*np.unique(load, return_counts=True)))
ok = load.min() >= 1 and load.max() <= C
print(f'p={p} |S|={len(S)} lines={len(L)} hist={ {int(k): int(v) for k, v in h.items()} }', 'OK' if ok else 'FAIL')
sys.exit(0 if ok else 1)
