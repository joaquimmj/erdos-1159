"""q = 2^r: random F_2-linear maps f (r x r binary matrices in the polynomial basis).
Distribution of (|D_f|, max weight) where D_f = {f(x)/x}, weight of m = dim ker(f - m x).
Usage: python3 char2_random.py r samples seed"""
import sys
import numpy as np
from gf import GF
r, N, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
F = GF(2, r)
q = F.q
rng = np.random.default_rng(seed)
bits = np.array([[(v >> i) & 1 for i in range(r)] for v in range(q)])
nz = np.arange(1, q)
inv = F.INV[nz]
res = {}
best = {}
for _ in range(N):
    B = rng.integers(0, q, size=r)          # images of basis vectors 1, x, ..., x^{r-1}
    fv = np.bitwise_xor.reduce(bits[:, :, None] * B[None, :, None], axis=1)[:, 0] if False else \
        np.bitwise_xor.reduce(np.where(bits.astype(bool), B[None, :], 0), axis=1)
    ratios = F.MUL[fv[nz], inv]
    cnt = np.bincount(ratios, minlength=q)
    D = int(np.count_nonzero(cnt))
    w = int(np.log2(cnt.max() + 1))
    res[(D, w)] = res.get((D, w), 0) + 1
    if w <= 2 and (D not in best):
        best[D] = B.tolist()
print(f"q={q}, {N} random F_2-linear maps; (|D_f|, max weight): count")
for k in sorted(res):
    print("  ", k, res[k])
print("smallest |D_f| with max weight <= 2:", min(best) if best else None)
