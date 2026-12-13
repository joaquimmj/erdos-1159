"""Sanity tests of hyperacc: (1) exact mode vs brute force over P^{d-1} for small p;
(2) random-net mode finds a planted cuspidal cubic; (3) eigenspace machinery finds the Hesse cubics."""
import numpy as np, itertools, time
from pgcore import *
build()
rng = np.random.default_rng(5)
# (1) brute force, p = 7, d = 4, random conditions
p = 7
for d in (3, 4):
    C = rng.integers(0, p, size=(30, d)); W = rng.integers(1, 3, size=30)
    top, _ = run_hyperacc(p, C, W, 0, N=5)
    best = 0
    for y in itertools.product(range(p), repeat=d):
        if not any(y): continue
        y = np.array(y); best = max(best, int(W[(C @ y) % p == 0].sum()))
    print('exact d=%d brute=%d hyperacc=%d' % (d, best, top[0][0]))
# (2) planted cuspidal cubic y z^2 = x^3 at p = 31 in a random 60-set; identity group, d = 10
p = 31
P = all_points(p)
cub = norm(np.array([(t, t ** 3 % p, 1) for t in range(p)] + [(0, 1, 0)]), p)
S = np.concatenate([cub, P[rng.choice(len(P), 60, replace=False)]])
S = norm(S, p); _, u = np.unique(index_of(S, p), return_index=True); S = S[np.sort(u)]
E = eval_monos(S, p, 3)
t0 = time.time(); top, info = run_hyperacc(p, E, np.ones(len(S), dtype=int), 1, T=20000, seed=3, N=5)
print('planted cubic: top counts', [c for c, _ in top[:3]], 'good', info, '%.1fs' % (time.time() - t0),
      'k95', detect_k95(len(S), 7, 20000))
# (3) Hesse group element T: (x,y,z)->(y,z,x); eigenspace dims for cubics
M = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
print('cyclic perm on cubics, eigen dims', [(l, len(B)) for l, B in eigenspaces(M, 13, 3)])
