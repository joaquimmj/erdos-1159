"""GF(q) (q = p or p^h, h <= 3) table arithmetic and PG(2,q) point enumeration.
Conventions (point order, reducing polynomials) match the wave-19 gf.py, so stored index lists
(sets_q9.json, sets_q27.json) refer to the same points."""
import numpy as np
IRRED = {9: [2, 2, 1], 25: [2, 4, 1], 27: [1, 2, 0, 1], 49: [3, 6, 1]}  # low -> high, monic

def factor(q):
    for p in range(2, q + 1):
        if q % p == 0:
            h, r = 0, q
            while r % p == 0: r //= p; h += 1
            assert r == 1
            return p, h

class GF:
    def __init__(self, q):
        self.q = q; p, h = factor(q); self.p, self.h = p, h
        vec = lambda a: [(a // p ** i) % p for i in range(h)]
        toint = lambda v: sum(c * p ** i for i, c in enumerate(v))
        A = np.zeros((q, q), dtype=np.int64); M = np.zeros((q, q), dtype=np.int64)
        for a in range(q):
            for b in range(q):
                A[a, b] = toint([(x + y) % p for x, y in zip(vec(a), vec(b))])
                if h == 1: M[a, b] = a * b % p
                else:
                    f = IRRED[q]; X = vec(a); Y = vec(b); Cc = [0] * (2 * h - 1)
                    for i in range(h):
                        for j in range(h): Cc[i + j] = (Cc[i + j] + X[i] * Y[j]) % p
                    for d in range(2 * h - 2, h - 1, -1):
                        c = Cc[d]
                        if c:
                            for i in range(h + 1): Cc[d - h + i] = (Cc[d - h + i] - c * f[i]) % p
                    M[a, b] = toint(Cc[:h])
        self.add, self.mul = A, M
        self.neg = np.array([int(np.nonzero(A[a] == 0)[0][0]) for a in range(q)])
        self.inv = np.array([0] + [int(np.nonzero(M[a] == 1)[0][0]) for a in range(1, q)])
        self.sub = A[:, self.neg]           # sub[a,b] = a - b
        # power table POW[a, k] = a^k for k < 2q
        P = np.zeros((q, 2 * q + 2), dtype=np.int64); P[:, 0] = 1
        for k in range(1, 2 * q + 2): P[:, k] = M[P[:, k - 1], np.arange(q)]
        self.pw = P

def points(F):
    q = F.q
    P = [(x, y, 1) for x in range(q) for y in range(q)] + [(x, 1, 0) for x in range(q)] + [(1, 0, 0)]
    return np.array(P, dtype=np.int64)

def normalize(F, v):
    for i in (2, 1, 0):
        if v[i]:
            iv = F.inv[v[i]]; return tuple(int(F.mul[iv, c]) for c in v)
    raise ValueError

class Plane:
    def __init__(self, q):
        self.F = F = GF(q); self.q = q
        self.P = points(F); self.N = len(self.P)
        self.idx = {tuple(map(int, v)): i for i, v in enumerate(self.P)}
    def dotvec(self, u, pts):
        F = self.F
        a = F.mul[u[0], pts[:, 0]]; a = F.add[a, F.mul[u[1], pts[:, 1]]]; return F.add[a, F.mul[u[2], pts[:, 2]]]
    def loads(self, S):
        """loads of all N lines (line u has dual coordinates self.P[u]) on the point set S (indices)."""
        pts = self.P[np.asarray(S)]; F = self.F
        L = np.zeros(self.N, dtype=np.int64)
        for j, u in enumerate(self.P):
            L[j] = int(np.count_nonzero(self.dotvec(u, pts) == 0))
        return L
