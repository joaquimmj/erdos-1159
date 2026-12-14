"""PG(2,q) for q = p or q = p^k (k = 2, 3) with explicit field arithmetic.

Field elements are integers 0..q-1.  For q = p they are residues; for q = p^k
they encode polynomials over F_p (base-p digits) modulo a fixed irreducible.
"""
import itertools

IRRED = {9: (3, [2, 2, 1]),      # x^2 + 2x + 2 over F_3 (primitive)
         27: (3, [1, 2, 0, 1]),  # x^3 + 2x + 1 over F_3
         25: (5, [2, 1, 1]),     # x^2 + x + 2 over F_5
         49: (7, [3, 1, 1])}     # x^2 + x + 3 over F_7


class Field:
    def __init__(self, q):
        self.q = q
        if q in IRRED:
            p, poly = IRRED[q]
            k = len(poly) - 1
        else:
            p, poly, k = q, None, 1
        self.p, self.k = p, k
        digs = [self._digits(a) for a in range(q)]
        self.add = [[self._num([(x + y) % p for x, y in zip(digs[a], digs[b])])
                     for b in range(q)] for a in range(q)]
        self.neg = [self._num([(-x) % p for x in digs[a]]) for a in range(q)]
        self.mul = [[0] * q for _ in range(q)]
        for a in range(q):
            for b in range(q):
                self.mul[a][b] = self._pmul(digs[a], digs[b], poly)
        self.inv = [None] * q
        for a in range(1, q):
            for b in range(1, q):
                if self.mul[a][b] == 1:
                    self.inv[a] = b
        assert all(self.inv[a] is not None for a in range(1, q)), "not a field"

    def _digits(self, a):
        return [(a // self.p ** i) % self.p for i in range(self.k)]

    def _num(self, d):
        return sum(x * self.p ** i for i, x in enumerate(d))

    def _pmul(self, a, b, poly):
        p, k = self.p, self.k
        prod = [0] * (2 * k - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                prod[i + j] = (prod[i + j] + x * y) % p
        if poly is None:
            return prod[0]
        for d in range(2 * k - 2, k - 1, -1):
            c = prod[d]
            if c:
                for i in range(k + 1):
                    prod[d - k + i] = (prod[d - k + i] - c * poly[i]) % p
        return self._num(prod[:k])

    def sub(self, a, b):
        return self.add[a][self.neg[b]]

    def pw(self, a, e):
        r = 1
        for _ in range(e):
            r = self.mul[r][a]
        return r


class Plane:
    """Points and lines of PG(2,q); points normalised with last nonzero coord = 1."""

    def __init__(self, q):
        F = self.F = Field(q)
        self.q = q
        pts = []
        for a in range(q):
            for b in range(q):
                pts.append((a, b, 1))
        for a in range(q):
            pts.append((a, 1, 0))
        pts.append((1, 0, 0))
        self.pts = pts
        self.idx = {P: i for i, P in enumerate(pts)}
        self.lines = []  # each line = sorted list of point indices
        for (u, v, w) in pts:  # dual coordinates
            L = [i for i, (a, b, c) in enumerate(pts)
                 if F.add[F.add[F.mul[u][a]][F.mul[v][b]]][F.mul[w][c]] == 0]
            self.lines.append(L)
        self.N = len(pts)
        self.pt_lines = [[] for _ in range(self.N)]
        for j, L in enumerate(self.lines):
            for i in L:
                self.pt_lines[i].append(j)
        self.line_of = {}
        for j, L in enumerate(self.lines):
            for a, b in itertools.combinations(L, 2):
                self.line_of[(a, b)] = j
                self.line_of[(b, a)] = j

    def norm(self, P):
        F = self.F
        a, b, c = P
        for x in (c, b, a):
            if x:
                ix = F.inv[x]
                return self.idx[(F.mul[a][ix], F.mul[b][ix], F.mul[c][ix])]
        raise ValueError

    def loads(self, S):
        Sset = set(S)
        return [sum(1 for i in L if i in Sset) for L in self.lines]


def read_witness(path, plane):
    S = []
    for line in open(path):
        line = line.split('#')[0].split()
        if len(line) == 3:
            S.append(plane.norm(tuple(int(x) for x in line)))
    return sorted(set(S))
