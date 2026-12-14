"""GF(3^h) for h = 1..4 and PG(2, 3^h); own small implementation (elements = ints, base-3 digits = coefficients).

Moduli (x^h = r(x)): h=1 trivial, h=2: x^2 = x + 1 (x^2 + 2x + 2), h=3: x^3 = x + 1 (x^3 + 2x + 2),
h=4: x^4 = x^3 + 1 (x^4 + 2x^3 + 2). All irreducible over F_3 (checked in selftest()).
"""
import itertools

RED = {1: [0], 2: [1, 1], 3: [1, 1, 0], 4: [1, 0, 0, 1]}


class Field:
    def __init__(self, h):
        self.h, self.q = h, 3 ** h
        q = self.q
        dig = [[(a // 3 ** i) % 3 for i in range(h)] for a in range(q)]
        enc = lambda v: sum(c * 3 ** i for i, c in enumerate(v))
        self.add = [[enc([(x + y) % 3 for x, y in zip(dig[a], dig[b])]) for b in range(q)] for a in range(q)]
        self.neg = [enc([(-x) % 3 for x in dig[a]]) for a in range(q)]
        red = RED[h]

        def mul(a, b):
            r = [0] * (2 * h)
            for i, x in enumerate(dig[a]):
                for j, y in enumerate(dig[b]):
                    r[i + j] = (r[i + j] + x * y) % 3
            for k in range(2 * h - 1, h - 1, -1):
                c = r[k]
                if c:
                    r[k] = 0
                    for i, t in enumerate(red):
                        r[k - h + i] = (r[k - h + i] + c * t) % 3
            return enc(r[:h])
        self.mul = [[mul(a, b) for b in range(q)] for a in range(q)]
        self.inv = [0] * q
        for a in range(1, q):
            self.inv[a] = next(b for b in range(1, q) if self.mul[a][b] == 1)
        self.frob = [self.mul[self.mul[a][a]][a] for a in range(q)]

    def sub(self, a, b):
        return self.add[a][self.neg[b]]


class Plane:
    """PG(2,q); points normalised (x,y,1), (x,1,0), (1,0,0); line [a,b,c] = {ax+by+cz=0}, same normalisation."""

    def __init__(self, h):
        F = self.F = Field(h)
        q = F.q
        self.pts = [(x, y, 1) for x in range(q) for y in range(q)] + [(x, 1, 0) for x in range(q)] + [(1, 0, 0)]
        self.N = len(self.pts)
        self.idx = {p: i for i, p in enumerate(self.pts)}
        M, A = F.mul, F.add
        self.lines = []
        for (a, b, c) in self.pts:
            self.lines.append([i for i, (x, y, z) in enumerate(self.pts) if A[A[M[a][x]][M[b][y]]][M[c][z]] == 0])
        self.ptlines = [[] for _ in range(self.N)]
        for j, L in enumerate(self.lines):
            for i in L:
                self.ptlines[i].append(j)

    def norm(self, v):
        F = self.F
        x, y, z = v
        if z:
            i = F.inv[z]
            return (F.mul[x][i], F.mul[y][i], 1)
        if y:
            i = F.inv[y]
            return (F.mul[x][i], 1, 0)
        return (1, 0, 0)

    def P(self, v):
        return self.idx[self.norm(v)]

    def loads(self, S):
        s = set(S)
        return [sum(1 for i in L if i in s) for L in self.lines]


def selftest():
    for h in (1, 2, 3, 4):
        F = Field(h)
        assert all(F.inv[a] for a in range(1, F.q))
        P = Plane(h) if h <= 3 else None
        if P:
            assert all(len(L) == F.q + 1 for L in P.lines)
    return True


if __name__ == '__main__':
    print(selftest())
