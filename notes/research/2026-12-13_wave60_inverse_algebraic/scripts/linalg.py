"""Rank over GF(q) by table-driven Gaussian elimination; Hilbert function of a point set."""
import numpy as np
from itertools import combinations_with_replacement

def rank(F, Mat):
    M = Mat.copy() % F.q if F.h == 1 else Mat.copy()
    r = 0; rows, cols = M.shape
    for c in range(cols):
        piv = np.nonzero(M[r:, c])[0]
        if len(piv) == 0: continue
        i = r + piv[0]
        if i != r: M[[r, i]] = M[[i, r]]
        M[r] = F.mul[F.inv[M[r, c]], M[r]]
        nz = np.nonzero(M[:, c])[0]; nz = nz[nz != r]
        if len(nz):
            f = M[nz, c][:, None]
            M[nz] = F.sub[M[nz], F.mul[f, M[r][None, :]]]
        r += 1
        if r == rows: break
    return r

def kernel_vector(F, Mat):
    """one nonzero vector v with Mat v = 0 (or None)."""
    M = Mat.copy(); rows, cols = M.shape; r = 0; pivcols = []
    for c in range(cols):
        if r == rows: break
        piv = np.nonzero(M[r:, c])[0]
        if len(piv) == 0: continue
        i = r + piv[0]
        if i != r: M[[r, i]] = M[[i, r]]
        M[r] = F.mul[F.inv[M[r, c]], M[r]]
        nz = np.nonzero(M[:, c])[0]; nz = nz[nz != r]
        if len(nz): M[nz] = F.sub[M[nz], F.mul[M[nz, c][:, None], M[r][None, :]]]
        pivcols.append(c); r += 1
    free = [c for c in range(cols) if c not in set(pivcols)]
    if not free: return None
    fc = free[0]; v = np.zeros(cols, dtype=np.int64); v[fc] = 1
    for k, c in enumerate(pivcols): v[c] = F.neg[M[k, fc]]
    return v

def monomials(d):
    return [(a, b, d - a - b) for a in range(d + 1) for b in range(d + 1 - a)]

def evalmat(F, pts, d):
    mons = monomials(d)
    E = np.empty((len(pts), len(mons)), dtype=np.int64)
    for k, (a, b, c) in enumerate(mons):
        E[:, k] = F.mul[F.mul[F.pw[pts[:, 0], a], F.pw[pts[:, 1], b]], F.pw[pts[:, 2], c]]
    return E

def hilbert(F, pts, dmax):
    """list of (d, rank_d, min(|S|, #monomials)) ; defect = generic - rank."""
    out = []
    for d in range(1, dmax + 1):
        E = evalmat(F, pts, d); r = rank(F, E); g = min(len(pts), E.shape[1])
        out.append((d, r, g))
        if r == len(pts): break
    return out

def D0(F, pts):
    """least degree of a nonzero form vanishing on all of pts."""
    d = 1
    while True:
        E = evalmat(F, pts, d)
        if rank(F, E) < E.shape[1]: return d
        d += 1
