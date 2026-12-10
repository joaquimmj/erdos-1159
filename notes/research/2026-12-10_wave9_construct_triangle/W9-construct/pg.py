"""Small numpy toolkit for PG(2,p), p prime. Independent of repo code."""
import numpy as np, itertools, sys

def all_points(p):
    pts = []
    for x in range(p):
        for y in range(p):
            pts.append((x, y, 1))
    for x in range(p):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    return np.array(pts, dtype=np.int64)

def norm(v, p):
    v = [int(x) % p for x in v]
    if v[2]:
        i = pow(v[2], -1, p); return (v[0]*i % p, v[1]*i % p, 1)
    if v[1]:
        i = pow(v[1], -1, p); return (v[0]*i % p, 1, 0)
    assert v[0]
    return (1, 0, 0)

def key(v, p):
    return (v[0]*p + v[1])*p + v[2]

def read_set(path, p):
    S = []
    for line in open(path):
        line = line.strip()
        if line and not line.startswith('#'):
            S.append(norm(map(int, line.split()), p))
    assert len(set(S)) == len(S)
    return np.array(S, dtype=np.int64)

def loads(S, p, L=None):
    if L is None: L = all_points(p)
    M = (L @ S.T) % p == 0
    return M.sum(1), L, M

def normalize_rows(A, p):
    A = A % p
    out = np.empty_like(A)
    for i, v in enumerate(A):
        out[i] = norm(v, p)
    return out

def mat_inv(M, p):
    M = [[int(x) % p for x in r] for r in M]
    n = 3; A = [r[:] + [int(i == j) for j in range(n)] for i, r in enumerate(M)]
    for c in range(n):
        piv = next(r for r in range(c, n) if A[r][c] % p)
        A[c], A[piv] = A[piv], A[c]
        iv = pow(A[c][c], -1, p)
        A[c] = [x*iv % p for x in A[c]]
        for r in range(n):
            if r != c and A[r][c]:
                f = A[r][c]; A[r] = [(x - f*y) % p for x, y in zip(A[r], A[c])]
    return np.array([r[n:] for r in A], dtype=np.int64)

def frame_map(P, Q, p):
    """unique projectivity sending P[i] -> Q[i] (4 points in general position)."""
    def base(F):
        M = np.array(F[:3], dtype=np.int64).T  # columns
        c = (mat_inv(M, p) @ np.array(F[3])) % p
        if any(x == 0 for x in c): return None
        return (M * c[None, :]) % p
    A = base(P); B = base(Q)
    if A is None or B is None: return None
    return (B @ mat_inv(A, p)) % p

def det3(M, p):
    M = np.array(M) % p
    return int(round(np.linalg.det(M.astype(float)))) % p
