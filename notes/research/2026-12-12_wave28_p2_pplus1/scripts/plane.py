"""PG(2,p), p prime: points = normalised vectors, lines = dual points, incidence by dot product."""
import itertools, numpy as np

def norm(v, p):
    v = [x % p for x in v]
    for x in v:
        if x:
            inv = pow(x, -1, p)
            return tuple(y * inv % p for y in v)
    raise ValueError

def plane(p):
    pts = sorted({norm(v, p) for v in itertools.product(range(p), repeat=3) if any(v)})
    P = np.array(pts, dtype=np.int64)
    A = ((P @ P.T) % p == 0).astype(np.int64)   # A[L,P] = 1 iff P on L (lines = dual points)
    return pts, A

def read_set(path, p, pts):
    idx = {q: i for i, q in enumerate(pts)}
    S = []
    for line in open(path):
        line = line.strip()
        if line and not line.startswith('#'):
            S.append(idx[norm(map(int, line.split()), p)])
    return S

def rank_mod(M, r):
    """rank of integer matrix M over F_r, r prime"""
    M = M.copy() % r
    n, m = M.shape
    rk = 0
    for c in range(m):
        piv = None
        for i in range(rk, n):
            if M[i, c]:
                piv = i; break
        if piv is None:
            continue
        M[[rk, piv]] = M[[piv, rk]]
        M[rk] = M[rk] * pow(int(M[rk, c]), -1, r) % r
        nz = np.nonzero(M[:, c])[0]
        for i in nz:
            if i != rk:
                M[i] = (M[i] - M[i, c] * M[rk]) % r
        rk += 1
        if rk == n:
            break
    return rk
