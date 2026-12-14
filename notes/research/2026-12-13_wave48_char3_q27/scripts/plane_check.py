"""Independent load checker in PG(2,q): points/lines as normalised homogeneous triples, incidence by dot product.
Affine (x, y) -> (x:y:1); slope point (m) -> (1:m:0); R = (0:1:0).
"""
import numpy as np
from gf3 import GF


class Plane:
    def __init__(self, F):
        self.F = F
        q = F.q
        pts = [(x, y, 1) for x in range(q) for y in range(q)] + [(1, m, 0) for m in range(q)] + [(0, 1, 0)]
        self.pts = pts
        self.idx = {p: i for i, p in enumerate(pts)}
        lines = pts  # same normalised triples (duality)
        A, M = F.add, F.mul
        inc = np.zeros((len(lines), len(pts)), dtype=bool)
        P = np.array(pts)
        for li, (a, b, c) in enumerate(lines):
            v = A[A[M[a, P[:, 0]], M[b, P[:, 1]]], M[c, P[:, 2]]]
            inc[li] = (v == 0)
        assert (inc.sum(1) == q + 1).all() and (inc.sum(0) == q + 1).all()
        self.inc = inc
        self.R = self.idx[(0, 1, 0)]

    def loads(self, S):
        v = np.zeros(len(self.pts), dtype=np.int64)
        v[list(S)] = 1
        return self.inc.astype(np.int64) @ v

    def affine(self, x, y):
        return self.idx[(x, y, 1)]

    def slope(self, m):
        return self.idx[(1, m, 0)]

    def pencil(self, S, P):
        L = self.loads(S)
        return sorted(L[self.inc[:, P]].tolist())
