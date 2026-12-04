"""Exhaustive: C1 = {xz = y^2} fixed (PGL(3,q) is transitive on nondegenerate conics), C2 any
nondegenerate conic != C1. Report whether C1 u C2 (F_q-points) blocks every line; best near-miss."""
import itertools, sys, numpy as np
from chk import pts
q = int(sys.argv[1])
P = np.array(pts(q)); n = len(P)
Inc = ((P @ P.T) % q == 0).astype(np.int16)           # Inc[i, L]
X, Y, Z = P[:, 0], P[:, 1], P[:, 2]
mon = np.stack([X*X, Y*Y, Z*Z, X*Y, X*Z, Y*Z]) % q      # 6 x n
z1 = (X*Z - Y*Y) % q == 0
coefs = []
for c in itertools.product(range(q), repeat=6):
    if not any(c): continue
    fi = next(i for i in range(6) if c[i])
    if c[fi] != 1: continue
    a, b, cc, d, e, f = c   # a x^2 + b y^2 + cc z^2 + d xy + e xz + f yz
    i2 = pow(2, -1, q)
    M = np.array([[a, d*i2, e*i2], [d*i2, b, f*i2], [e*i2, f*i2, cc]]) % q
    det = int(round(np.linalg.det(M.astype(float)))) % q  # small ints, exact enough
    det = (M[0,0]*(M[1,1]*M[2,2]-M[1,2]*M[2,1]) - M[0,1]*(M[1,0]*M[2,2]-M[1,2]*M[2,0]) + M[0,2]*(M[1,0]*M[2,1]-M[1,1]*M[2,0])) % q
    if det: coefs.append(c)
C = np.array(coefs)
print("q", q, "nondegenerate conics", len(C), "expected", q**5 - q**2)
best = None; nblock = 0; hist = {}
for s in range(0, len(C), 20000):
    V = (C[s:s+20000] @ mon) % q == 0
    U = V | z1
    cnt = U.astype(np.int16) @ Inc
    miss = (cnt == 0).sum(1); mx = cnt.max(1)
    same = (V == z1).all(1)
    for m in np.unique(miss[~same]): hist[int(m)] = hist.get(int(m), 0) + int(((miss == m) & ~same).sum())
    nblock += int(((miss == 0) & ~same).sum())
    assert (mx[~same] <= 4).all()
    k = np.argmin(np.where(same, 10**6, miss))
    if best is None or miss[k] < best[0]: best = (int(miss[k]), tuple(C[s+k]), int(U[k].sum()))
print("blocking unions:", nblock, "best (miss, conic2 coeffs [x2,y2,z2,xy,xz,yz], |S|):", best)
print("miss histogram:", dict(sorted(hist.items())))
