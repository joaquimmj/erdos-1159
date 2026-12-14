"""Rank over F_r (r prime, numpy) and over GF(q) (table-driven, small matrices)."""
import numpy as np

def rank_mod(M, r):
    A = np.array(M, dtype=np.int64) % r
    rows, cols = A.shape
    rk = 0
    for c in range(cols):
        if rk == rows:
            break
        piv = np.nonzero(A[rk:, c])[0]
        if len(piv) == 0:
            continue
        i = rk + piv[0]
        if i != rk:
            A[[rk, i]] = A[[i, rk]]
        inv = pow(int(A[rk, c]), r - 2, r)
        A[rk] = (A[rk] * inv) % r
        nz = np.nonzero(A[:, c])[0]
        nz = nz[nz != rk]
        if len(nz):
            A[nz] = (A[nz] - np.outer(A[nz, c], A[rk])) % r
        rk += 1
    return rk

def rank_gf(M, F):
    """Rank over GF(q) given a plane.Field F (entries are field-element codes)."""
    A = [list(row) for row in M]
    rows = len(A); cols = len(A[0]) if rows else 0
    rk = 0
    for c in range(cols):
        piv = next((i for i in range(rk, rows) if A[i][c]), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = F.inv[A[rk][c]]
        A[rk] = [F.mul[inv][x] for x in A[rk]]
        for i in range(rows):
            if i != rk and A[i][c]:
                f = A[i][c]
                A[i] = [F.sub(x, F.mul[f][y]) for x, y in zip(A[i], A[rk])]
        rk += 1
        if rk == rows:
            break
    return rk
