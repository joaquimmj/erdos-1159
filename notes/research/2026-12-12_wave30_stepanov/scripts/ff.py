# Small finite-field toolkit for this wave: GF(q) tables (via gf.py), PG(2,q) points/lines,
# loads, rank over GF(q) by Gaussian elimination (numpy, table based for q = p^h, modular for primes),
# and set loaders for the repo's set files.
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf import PG, GF, normalize

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..', '..'))   # repo root

class Field:
    def __init__(self, q):
        self.F = GF(q); self.q = q; self.p = self.F.p; self.h = self.F.h
        self.ADD = np.array(self.F.add, dtype=np.int64)
        self.MUL = np.array(self.F.mul, dtype=np.int64)
        self.NEG = np.array(self.F.neg, dtype=np.int64)
        self.INV = np.array([0] + list(self.F.inv[1:]), dtype=np.int64)
        self.prime = (self.h == 1)
    def mul(self, a, b): return self.F.mul[a][b]
    def add(self, a, b): return self.F.add[a][b]
    def pw(self, a, k):
        r = 1
        for _ in range(k): r = self.F.mul[r][a]
        return r

def rank(Fd, M):
    """rank of matrix M (entries field elements as ints) over GF(q)."""
    A = np.array(M, dtype=np.int64)
    if A.size == 0: return 0
    nr, nc = A.shape; r = 0
    if Fd.prime:
        p = Fd.p; A %= p
        for c in range(nc):
            if r == nr: break
            piv = np.nonzero(A[r:, c])[0]
            if len(piv) == 0: continue
            i = r + piv[0]
            if i != r: A[[r, i]] = A[[i, r]]
            inv = pow(int(A[r, c]), p - 2, p)
            A[r] = (A[r] * inv) % p
            col = A[r + 1:, c].copy()
            nz = np.nonzero(col)[0]
            if len(nz):
                A[r + 1 + nz] = (A[r + 1 + nz] - np.outer(col[nz], A[r])) % p
            r += 1
        return r
    ADD, MUL, NEG, INV = Fd.ADD, Fd.MUL, Fd.NEG, Fd.INV
    for c in range(nc):
        if r == nr: break
        piv = np.nonzero(A[r:, c])[0]
        if len(piv) == 0: continue
        i = r + piv[0]
        if i != r: A[[r, i]] = A[[i, r]]
        A[r] = MUL[INV[A[r, c]], A[r]]
        col = A[r + 1:, c]
        nz = np.nonzero(col)[0]
        if len(nz):
            rows = r + 1 + nz
            # A[rows] -= col * A[r]
            prod = MUL[col[nz][:, None], A[r][None, :]]
            A[rows] = ADD[A[rows], NEG[prod]]
        r += 1
    return r

def load_coords_txt(path, q):
    G = PG(q); S = []
    for line in open(path):
        if line.startswith('#') or not line.strip(): continue
        v = tuple(int(a) % q for a in line.split()[:3])
        S.append(G.idx[normalize(G.F, v)])
    return sorted(set(S))

def loads(G, S):
    Ss = set(S); return [len(Ss.intersection(l)) for l in G.L]

def repo(*parts): return os.path.join(ROOT, *parts)
