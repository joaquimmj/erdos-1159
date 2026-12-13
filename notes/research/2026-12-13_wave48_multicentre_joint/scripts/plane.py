"""Finite fields GF(p^r) (small) and the Desarguesian plane PG(2,q).

Field elements are integers 0..q-1 (base-p digit vectors of polynomial
coefficients).  Points / lines are normalised homogeneous triples.
"""
import itertools

CONWAY = {  # monic irreducible polynomials, low degree first: c0 + c1 X + ... + X^r
    (3, 2): [2, 2, 1],      # X^2 + 2X + 2   (primitive)
    (3, 3): [1, 2, 0, 1],   # X^3 + 2X + 1   (primitive)
    (2, 2): [1, 1, 1],
    (2, 3): [1, 1, 0, 1],
    (5, 2): [2, 4, 1],
    (2, 4): [1, 1, 0, 0, 1],
}


def factor_pp(q):
    for p in range(2, q + 1):
        if q % p == 0:
            r, t = 0, q
            while t % p == 0:
                t //= p
                r += 1
            assert t == 1, "q must be a prime power"
            return p, r


class GF:
    def __init__(self, q):
        self.q = q
        self.p, self.r = factor_pp(q)
        p, r = self.p, self.r
        if r == 1:
            self.add = [[(a + b) % p for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % p for b in range(q)] for a in range(q)]
        else:
            mod = CONWAY[(p, r)]

            def vec(a):
                return [(a // p ** i) % p for i in range(r)]

            def num(v):
                return sum(c * p ** i for i, c in enumerate(v))

            def pmul(u, v):
                w = [0] * (2 * r - 1)
                for i, a in enumerate(u):
                    for j, b in enumerate(v):
                        w[i + j] = (w[i + j] + a * b) % p
                for k in range(2 * r - 2, r - 1, -1):
                    c = w[k]
                    if c:
                        w[k] = 0
                        for i in range(r):
                            w[k - r + i] = (w[k - r + i] - c * mod[i]) % p
                return w[:r]

            V = [vec(a) for a in range(q)]
            self.add = [[num([(x + y) % p for x, y in zip(V[a], V[b])]) for b in range(q)] for a in range(q)]
            self.mul = [[num(pmul(V[a], V[b])) for b in range(q)] for a in range(q)]
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]
        self.inv = [None] + [next(b for b in range(q) if self.mul[a][b] == 1) for a in range(1, q)]
        self.sub = [[self.add[a][self.neg[b]] for b in range(q)] for a in range(q)]


class Plane:
    """PG(2,q); points and lines both indexed 0..N-1."""

    def __init__(self, q):
        F = GF(q)
        self.F, self.q = F, q
        pts = []
        for x in range(q):
            for y in range(q):
                pts.append((x, y, 1))
        for x in range(q):
            pts.append((x, 1, 0))      # wait: (x,1,0) and (1,0,0)
        pts.append((1, 0, 0))
        self.pts = pts
        self.idx = {P: i for i, P in enumerate(pts)}
        self.N = len(pts)
        # lines: [a,b,c] with a x + b y + c z = 0, same normal form
        self.lines = list(pts)
        add, mul = F.add, F.mul
        self.L = []
        for (a, b, c) in self.lines:
            on = [i for i, (x, y, z) in enumerate(pts)
                  if add[add[mul[a][x]][mul[b][y]]][mul[c][z]] == 0]
            assert len(on) == q + 1
            self.L.append(on)
        self.through = [[] for _ in range(self.N)]
        for j, on in enumerate(self.L):
            for i in on:
                self.through[i].append(j)

    def normalise(self, v):
        F = self.F
        for k in (2, 1, 0):
            if v[k]:
                # make the last nonzero coordinate ... use convention of pts
                break
        x, y, z = v
        if z:
            iz = F.inv[z]
            return (F.mul[x][iz], F.mul[y][iz], 1)
        if y:
            iy = F.inv[y]
            return (F.mul[x][iy], 1, 0)
        return (1, 0, 0)

    def point(self, v):
        return self.idx[self.normalise(v)]

    def line_of(self, abc):
        return self.idx[self.normalise(abc)]  # lines indexed like points
