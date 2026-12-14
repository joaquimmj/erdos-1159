"""Own GF(2^r) arithmetic and PG(2,2^r) incidence (independent of gf.py and of wave-25 planes.py).

Field: GF(2^r) = F_2[t]/(m(t)), elements are ints (bit k = coefficient of t^k).
Points/lines of PG(2,q): normalised triples; point index and line index share the same normal form
(first nonzero coordinate equal to 1), and P is on L iff the dot product vanishes.
"""
import numpy as np

PRIM = {2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000011, 7: 0b10000011,
        8: 0b100011101, 9: 0b1000010001}


class GF2r:
    def __init__(self, r, mod=None):
        self.r, self.q = r, 1 << r
        self.mod = mod or PRIM[r]
        q = self.q
        exp = [0] * (2 * q)
        x = 1
        for e in range(q - 1):
            exp[e] = x
            x <<= 1
            if x & q:
                x ^= self.mod
        assert x == 1 and len(set(exp[:q - 1])) == q - 1, "modulus not primitive"
        for e in range(q - 1, 2 * q):
            exp[e] = exp[e - (q - 1)]
        log = [0] * q
        for e in range(q - 1):
            log[exp[e]] = e
        self.exp, self.log = exp, log
        M = np.zeros((q, q), dtype=np.int32)
        for a in range(1, q):
            for b in range(1, q):
                M[a, b] = exp[log[a] + log[b]]
        self.M = M
        self.inv = [0] + [exp[(q - 1 - log[a]) % (q - 1)] for a in range(1, q)]

    def mul(self, a, b):
        return int(self.M[a, b])

    def pw(self, a, e):
        if a == 0:
            return 0 if e else 1
        return self.exp[(self.log[a] * e) % (self.q - 1)]

    def tr(self, a):
        s, x = 0, a
        for _ in range(self.r):
            s ^= x
            x = self.mul(x, x)
        return s


def points(F):
    q = F.q
    P = [(1, y, z) for y in range(q) for z in range(q)] + [(0, 1, z) for z in range(q)] + [(0, 0, 1)]
    return P


class Plane:
    """PG(2,q). Point (x:y:z); affine point (x,y) <-> (x:y:1); idx maps triples to indices."""

    def __init__(self, F):
        self.F = F
        q = F.q
        self.q = q
        self.pts = points(F)
        self.N = len(self.pts)
        self.idx = {p: i for i, p in enumerate(self.pts)}
        M = F.M
        A = np.array(self.pts, dtype=np.int64)
        inc = []
        for (a, b, c) in self.pts:  # line a x + b y + c z = 0
            v = M[a][A[:, 0]] ^ M[b][A[:, 1]] ^ M[c][A[:, 2]]
            inc.append(np.nonzero(v == 0)[0])
        self.lines = np.array(inc, dtype=np.int64)  # N x (q+1)
        assert self.lines.shape == (self.N, q + 1)

    def norm(self, x, y, z):
        F = self.F
        for c in (x, y, z):
            if c:
                i = F.inv[c]
                return self.idx[(F.mul(x, i), F.mul(y, i), F.mul(z, i))]
        raise ValueError

    def aff(self, x, y):
        return self.norm(x, y, 1)

    def loads(self, S):
        chi = np.zeros(self.N, dtype=np.int64)
        chi[list(S)] = 1
        return chi[self.lines].sum(axis=1)

    def hist(self, S):
        L = self.loads(S)
        u, c = np.unique(L, return_counts=True)
        return dict(zip(u.tolist(), c.tolist()))
