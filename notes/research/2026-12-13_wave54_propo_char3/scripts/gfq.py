"""(Copied from wave 52 scripts, unchanged except for this docstring line.) GF(q) (q = prime power, small) and PG(2,q) by lookup tables; elements are ints 0..q-1
(base-p digits of the polynomial coefficients).  Used for the characteristic-3 tests (q = 9, 27, 81)
and for cross-checks at small primes."""
import itertools

import numpy as np


def _polymulmod(a, b, mod, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % p
    n = len(mod) - 1
    for d in range(len(r) - 1, n - 1, -1):
        c = r[d]
        if c:
            for k in range(n + 1):
                r[d - n + k] = (r[d - n + k] - c * mod[k]) % p
    return (r + [0] * n)[:n]


class GF:
    def __init__(self, p, r):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        enc = lambda v: sum(c * p ** i for i, c in enumerate(v))
        dec = lambda x: [(x // p ** i) % p for i in range(r)]
        if r == 1:
            mod = [0, 1]
        else:
            for tail in itertools.product(range(p), repeat=r):
                mod = list(tail) + [1]
                if mod[0] == 0:
                    continue
                # primitive test: x has order q-1
                x = [0, 1] + [0] * (r - 2)
                y, k = x[:], 1
                one = [1] + [0] * (r - 1)
                while y != one and k <= q:
                    y = _polymulmod(y, x, mod, p)
                    k += 1
                if k == q - 1:
                    break
        self.add = np.zeros((q, q), dtype=np.int64)
        self.mul = np.zeros((q, q), dtype=np.int64)
        for a in range(q):
            da = dec(a)
            for b in range(q):
                db = dec(b)
                self.add[a, b] = enc([(x + y) % p for x, y in zip(da, db)])
                self.mul[a, b] = enc(_polymulmod(da, db, mod, p)) if r > 1 else (a * b) % p
        self.neg = np.array([int(np.where(self.add[a] == 0)[0][0]) for a in range(q)])
        self.inv = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.inv[a] = int(np.where(self.mul[a] == 1)[0][0])
        self.sub = self.add[:, self.neg]

    def pw(self, a, n):
        r = 1
        for _ in range(n):
            r = int(self.mul[r, a])
        return r


class PlaneQ:
    def __init__(self, F):
        self.F, self.q = F, F.q
        q = self.q
        self.N = q * q + q + 1
        self._c = {}

    def normv(self, V):
        F = self.F
        nz0 = V[:, 0] != 0
        nz1 = (~nz0) & (V[:, 1] != 0)
        lead = np.where(nz0, V[:, 0], np.where(nz1, V[:, 1], V[:, 2]))
        iv = F.inv[lead]
        return F.mul[V, iv[:, None]]

    def index(self, V):
        q = self.q
        return np.where(V[:, 0] == 1, V[:, 1] * q + V[:, 2], np.where(V[:, 1] == 1, q * q + V[:, 2], q * q + q))

    def unindex(self, i):
        q = self.q
        if i < q * q:
            return (1, i // q, i % q)
        if i < q * q + q:
            return (0, 1, i - q * q)
        return (0, 0, 1)

    def norm(self, v):
        return tuple(int(x) for x in self.normv(np.array([v], dtype=np.int64))[0])

    def lines_through(self, s):
        s = tuple(int(c) for c in s)
        if s in self._c:
            return self._c[s]
        F, q = self.F, self.q
        x, y, z = s
        n = F.neg
        if z:
            u, v = (z, 0, n[x]), (0, z, n[y])
        elif y:
            u, v = (y, n[x], 0), (0, 0, 1)
        else:
            u, v = (0, 1, 0), (0, 0, 1)
        lam = np.arange(q, dtype=np.int64)
        V = np.stack([F.add[u[i], F.mul[lam, v[i]]] for i in range(3)], axis=1)
        V = np.vstack([V, np.array([v], dtype=np.int64)])
        r = self.index(self.normv(V))
        self._c[s] = r
        return r

    def points(self):
        return [self.unindex(i) for i in range(self.N)]

    def loads(self, S):
        L = np.zeros(self.N, dtype=np.int32)
        for s in S:
            L[self.lines_through(s)] += 1
        return L

    def apply(self, g, S):
        F = self.F
        out = []
        for s in S:
            w = [0, 0, 0]
            for i in range(3):
                acc = 0
                for j in range(3):
                    acc = int(F.add[acc, F.mul[g[i][j], s[j]]])
                w[i] = acc
            out.append(self.norm(w))
        return out

    def det(self, g):
        F = self.F
        m, a, s = F.mul, F.add, F.sub
        t1 = m[g[0][0], s[m[g[1][1], g[2][2]], m[g[1][2], g[2][1]]]]
        t2 = m[g[0][1], s[m[g[1][0], g[2][2]], m[g[1][2], g[2][0]]]]
        t3 = m[g[0][2], s[m[g[1][0], g[2][1]], m[g[1][1], g[2][0]]]]
        return int(a[s[t1, t2], t3])


def cubic_points(P, Fpoly):
    """points of PG(2,q) where the cubic form Fpoly(x,y,z) (a python function using P.F) vanishes."""
    return [pt for pt in P.points() if Fpoly(*pt) == 0]
