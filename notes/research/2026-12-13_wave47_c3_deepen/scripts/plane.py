"""GF(3^h) (h = 1..5) and PG(2,q): own implementation (polynomial basis, Conway-type irreducibles)."""
import itertools

IRR = {1: [0], 2: [1, 1], 3: [1, 1, 0], 4: [1, 0, 0, 1], 5: [2, 1, 0, 0, 0]}
# x^h = sum IRR[h][i] x^i, i.e. Conway polynomials x^2+2x+2, x^3+2x+1 (here x^3-x-1), x^4+2x^3+2, x^5+2x+1


class GF:
    def __init__(self, p, h, red):
        self.p, self.h, self.q = p, h, p ** h
        q = self.q
        self.vec = [tuple((a // p ** i) % p for i in range(h)) for a in range(q)]
        idx = {v: a for a, v in enumerate(self.vec)}
        self.add = [[idx[tuple((x + y) % p for x, y in zip(self.vec[a], self.vec[b]))] for b in range(q)] for a in range(q)]
        self.neg = [idx[tuple((-x) % p for x in self.vec[a])] for a in range(q)]
        def pm(a, b):
            r = [0] * (2 * h)
            for i, x in enumerate(self.vec[a]):
                for j, y in enumerate(self.vec[b]):
                    r[i + j] = (r[i + j] + x * y) % p
            for k in range(2 * h - 1, h - 1, -1):
                c = r[k]
                if c:
                    r[k] = 0
                    for i, t in enumerate(red):
                        r[k - h + i] = (r[k - h + i] + c * t) % p
            return idx[tuple(r[:h])]
        self.mul = [[pm(a, b) for b in range(q)] for a in range(q)]
        self.inv = [0] * q
        for a in range(1, q):
            for b in range(1, q):
                if self.mul[a][b] == 1:
                    self.inv[a] = b
        # find generator
        for g in range(2, q):
            x, seen = 1, set()
            for _ in range(q - 1):
                x = self.mul[x][g]; seen.add(x)
            if len(seen) == q - 1:
                self.gen = g; break
        else:
            self.gen = 1 if q == 2 else 2
        self.log = {}; x = 1
        for e in range(q - 1):
            self.log[x] = e; x = self.mul[x][self.gen]
        self.exp = [0] * (q - 1)
        for a, e in self.log.items():
            self.exp[e] = a
        self.frob = [self.pw(a, p) for a in range(q)]
        # trace to F_p (as integer 0..p-1)
        self.tr = []
        for a in range(q):
            t, x = 0, a
            for _ in range(h):
                t = self.add[t][x]; x = self.frob[x]
            self.tr.append(self.vec[t][0])

    def pw(self, a, e):
        r = 1
        for _ in range(e):
            r = self.mul[r][a]
        return r

    def sub(self, a, b):
        return self.add[a][self.neg[b]]


def field(q):
    h = {3: 1, 9: 2, 27: 3, 81: 4, 243: 5}[q]
    return GF(3, h, IRR[h])


class PG2:
    def __init__(self, F):
        self.F = F; q = F.q
        pts = []
        for x in range(q):
            for y in range(q):
                pts.append((x, y, 1))
        for x in range(q):
            pts.append((x, 1, 0))
        pts.append((1, 0, 0))
        self.pts = pts; self.N = len(pts)
        self.idx = {p: i for i, p in enumerate(pts)}
        # lines: same normalised coordinates [a,b,c]: ax+by+cz=0
        M, A = F.mul, F.add
        self.lines = []
        for (a, b, c) in pts:
            L = [i for i, (x, y, z) in enumerate(pts) if A[A[M[a][x]][M[b][y]]][M[c][z]] == 0]
            self.lines.append(L)
        self.lidx = {p: i for i, p in enumerate(pts)}  # line with coords p
        self.ptlines = [[] for _ in range(self.N)]
        for j, L in enumerate(self.lines):
            for i in L:
                self.ptlines[i].append(j)

    def norm(self, v):
        F = self.F
        x, y, z = v
        if z:
            i = F.inv[z]; return (F.mul[x][i], F.mul[y][i], 1)
        if y:
            i = F.inv[y]; return (F.mul[x][i], 1, 0)
        return (1, 0, 0)

    def P(self, v):
        return self.idx[self.norm(v)]

    def line_through(self, i, j):
        s = set(self.ptlines[i]) & set(self.ptlines[j])
        return s.pop()

    def loads(self, S):
        Sset = set(S)
        return [sum(1 for i in L if i in Sset) for L in self.lines]
