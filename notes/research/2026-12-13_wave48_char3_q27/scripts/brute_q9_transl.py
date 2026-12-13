"""Brute-force cross-check of orbit_sat.py at q = 9, map transl: enumerate all translation-invariant B0(k) sets
with column 0 = {0,1} directly (3 cosets x C(9,2) choices x slope sets) and count them."""
import sys, os, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf3 import GF
F = GF(3, 2); q = 9; A, Mu = F.add, F.mul
reps = [0, 3, 6]
cnt = {k: 0 for k in range(1, 5)}
pairs = list(itertools.combinations(range(q), 2))
for Y1 in pairs:
    for Y2 in pairs:
        Y = {0: (0, 1), 3: Y1, 6: Y2}
        aff = [(x, y) for r in reps for j in range(3) for y in Y[r] for x in [int(A[r, j])]]
        # loads of non-vertical lines from affine part
        load = np.zeros((q, q), dtype=int)
        for (x, y) in aff:
            for m in range(q):
                load[m, int(F.sub[y, Mu[m, x]])] += 1
        mn, mx = load.min(1), load.max(1)
        need = [m for m in range(q) if mn[m] == 0]        # must be in I
        forbid = [m for m in range(q) if mx[m] >= 4]      # must not be in I
        if any(mx[m] > 4 for m in range(q)) or set(need) & set(forbid):
            continue
        free = [m for m in range(q) if m not in need and m not in forbid]
        for k in range(1, 5):
            if k >= len(need):
                cnt[k] += len(list(itertools.combinations(free, k - len(need))))
print("brute force transl-invariant B0(k) with column0={0,1}, q=9:", cnt)
