"""Minimal finite-field arithmetic for GF(p) and GF(3^r) (r = 2, 3) plus PG(2,q) incidence.

Elements of GF(q) are integers 0..q-1.  For q = p prime: usual arithmetic mod p.
For q = 3^r: integer i <-> polynomial sum d_j t^j (base-3 digits), modulo a fixed irreducible
polynomial (t^2 + 1 for r = 2? no: t^2+1 is irreducible over GF(3); t^3 - t - 1 for r = 3).
"""
import numpy as np

IRRED = {9: [1, 0, 1], 27: [2, 2, 0, 1]}   # low-to-high coefficients of monic irreducible: t^2+1 ; t^3+2t+2 = t^3 - t - 1


class GF:
    def __init__(self, q):
        self.q = q
        if q in IRRED:
            self.p, self.r = 3, len(IRRED[q]) - 1
        else:
            self.p, self.r = q, 1
        p, r = self.p, self.r
        if r == 1:
            a = np.arange(q)
            self.add = (a[:, None] + a[None, :]) % q
            self.mul = (a[:, None] * a[None, :]) % q
        else:
            dig = lambda i: [(i // p ** j) % p for j in range(r)]
            num = lambda d: sum(c * p ** j for j, c in enumerate(d))
            self.add = np.zeros((q, q), dtype=np.int64)
            self.mul = np.zeros((q, q), dtype=np.int64)
            f = IRRED[q]
            for i in range(q):
                for j in range(q):
                    di, dj = dig(i), dig(j)
                    self.add[i, j] = num([(x + y) % p for x, y in zip(di, dj)])
                    prod = [0] * (2 * r - 1)
                    for a_, x in enumerate(di):
                        for b_, y in enumerate(dj):
                            prod[a_ + b_] = (prod[a_ + b_] + x * y) % p
                    for k in range(2 * r - 2, r - 1, -1):   # reduce t^k, k >= r
                        c = prod[k]
                        if c:
                            prod[k] = 0
                            for j2 in range(r):
                                prod[k - r + j2] = (prod[k - r + j2] - c * f[j2]) % p
                    self.mul[i, j] = num(prod[:r])
        self.neg = np.array([int(np.where(self.add[i] == 0)[0][0]) for i in range(q)])
        self.sub = self.add[:, self.neg]          # sub[i,j] = i - j
        sq = set(int(self.mul[x, x]) for x in range(1, q))
        self.chi = np.array([0] + [1 if x in sq else -1 for x in range(1, q)])
        assert sum(self.chi) == 0

    def points(self):
        q = self.q
        pts = [(x, y, 1) for x in range(q) for y in range(q)] + [(1, m, 0) for m in range(q)] + [(0, 1, 0)]
        return pts

    def lines_incidence(self):
        """Return (pts, lines) where lines is a list of lists of point indices (PG(2,q))."""
        q = self.q
        pts = self.points()
        idx = {P: i for i, P in enumerate(pts)}
        add, mul = self.add, self.mul
        lines = []
        coeffs = [(a, b, 1) for a in range(q) for b in range(q)] + [(a, 1, 0) for a in range(q)] + [(1, 0, 0)]
        for (a, b, c) in coeffs:
            L = [i for i, (x, y, z) in enumerate(pts) if add[add[mul[a, x], mul[b, y]], mul[c, z]] == 0]
            assert len(L) == q + 1
            lines.append(L)
        return pts, lines
