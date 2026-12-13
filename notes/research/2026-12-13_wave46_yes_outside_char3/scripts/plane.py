"""PG(2,q) helpers on top of gf.py: points, lines, loads, simple invariants.

Points are normalised triples; affine point (x,y) = (x:y:1); slope point (m) = (1:m:0);
vertical point (0:1:0).  Lines are normalised triples [u:v:w] with ux+vy+wz = 0.
"""
import numpy as np
from collections import Counter
from gf import tables


class Plane:
    def __init__(self, q):
        self.q = q
        self.p, self.r, self.add, self.mul, _ = tables(q)
        add, mul = self.add, self.mul
        self.neg = np.array([int(np.where(add[i] == 0)[0][0]) for i in range(q)])
        self.inv = np.zeros(q, dtype=int)
        for i in range(1, q):
            self.inv[i] = int(np.where(mul[i] == 1)[0][0])
        pts = []
        for x in range(q):
            for y in range(q):
                pts.append((x, y, 1))
        for m in range(q):
            pts.append((1, m, 0))
        pts.append((0, 1, 0))
        self.pts = pts
        self.idx = {P: i for i, P in enumerate(pts)}
        self.N = len(pts)
        # incidence: line list as arrays of point indices; same normalisation for lines
        lines = pts  # dual coordinates use the same normal forms
        inc = []
        for (u, v, w) in lines:
            row = []
            for i, (x, y, z) in enumerate(pts):
                s = add[add[mul[u, x], mul[v, y]], mul[w, z]]
                if s == 0:
                    row.append(i)
            inc.append(np.array(row))
        self.lines = inc
        M = np.zeros((self.N, self.N), dtype=np.int8)
        for li, row in enumerate(inc):
            M[li, row] = 1
        self.M = M

    def power(self, x, k):
        r = 1
        for _ in range(k):
            r = self.mul[r, x]
        return r

    def aff(self, x, y):
        return self.idx[(x, y, 1)]

    def loads(self, S):
        v = np.zeros(self.N, dtype=np.int32)
        v[list(S)] = 1
        return self.M.astype(np.int32) @ v

    def point_profile(self, S):
        """sorted multiset over points of S of the load histogram of the lines through it"""
        ld = self.loads(S)
        prof = []
        Mt = self.M.T
        for P in S:
            ls = np.nonzero(Mt[P])[0]
            prof.append(tuple(sorted(Counter(ld[ls]).items())))
        return Counter(prof)
