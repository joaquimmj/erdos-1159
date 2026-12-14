"""Minimal PG(2,q) for q = p prime or q = 3^r (r = 2, 3), self-contained."""
import itertools
import numpy as np

CONWAY = {(3, 2): [2, 2, 1], (3, 3): [1, 2, 0, 1]}  # x^2+2x+2, x^3+2x+1 (coeffs low->high)


class Field:
    def __init__(self, p, r=1):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        if r == 1:
            el = np.arange(q)
            self.add = (el[:, None] + el[None, :]) % p
            self.mul = (el[:, None] * el[None, :]) % p
        else:
            mod = CONWAY[(p, r)]
            vec = [np.array(d[::-1]) for d in itertools.product(range(p), repeat=r)]
            # element index = sum c_i p^i with c_i coefficient of x^i
            def idx(v): return int(sum(int(c) * p ** i for i, c in enumerate(v)))
            vecs = [np.array([(n // p ** i) % p for i in range(r)]) for n in range(q)]
            def pm(a, b):
                prod = np.zeros(2 * r - 1, dtype=int)
                for i in range(r):
                    for j in range(r):
                        prod[i + j] += a[i] * b[j]
                for k in range(2 * r - 2, r - 1, -1):
                    c = prod[k] % p
                    if c:
                        prod[k] = 0
                        for i in range(r):
                            prod[k - r + i] -= c * mod[i]
                return prod[:r] % p
            self.add = np.array([[idx((vecs[a] + vecs[b]) % p) for b in range(q)] for a in range(q)])
            self.mul = np.array([[idx(pm(vecs[a], vecs[b])) for b in range(q)] for a in range(q)])
        self.neg = np.array([int(np.where(self.add[a] == 0)[0][0]) for a in range(q)])
        self.inv = np.zeros(q, dtype=int)
        for a in range(1, q):
            self.inv[a] = int(np.where(self.mul[a] == 1)[0][0])

    def pw(self, a, e):
        r = 1
        for _ in range(e):
            r = self.mul[r, a]
        return int(r)


class Plane:
    def __init__(self, F):
        self.F = F
        q = F.q
        pts = []
        for v in itertools.product(range(q), repeat=3):
            if any(v) and v[[i for i in range(3) if v[i]][0]] == 1:
                pts.append(v)
        self.pts = pts
        self.idx = {v: i for i, v in enumerate(pts)}
        P = np.array(pts)
        n = len(pts)
        inc = np.zeros((n, n), dtype=bool)
        for j, l in enumerate(pts):  # lines have same coordinates
            s = F.mul[P[:, 0], l[0]]
            s = F.add[s, F.mul[P[:, 1], l[1]]]
            s = F.add[s, F.mul[P[:, 2], l[2]]]
            inc[:, j] = (s == 0)
        self.inc = inc
        self.n = n

    def normalise(self, v):
        F = self.F
        v = list(v)
        k = [i for i in range(3) if v[i]][0]
        c = F.inv[v[k]]
        return tuple(int(F.mul[c, x]) for x in v)

    def loads(self, S):
        return self.inc[S, :].sum(axis=0)

    def cross(self, a, b):
        F = self.F
        def sub(x, y): return F.add[x, F.neg[y]]
        return (int(sub(F.mul[a[1], b[2]], F.mul[a[2], b[1]])),
                int(sub(F.mul[a[2], b[0]], F.mul[a[0], b[2]])),
                int(sub(F.mul[a[0], b[1]], F.mul[a[1], b[0]])))


def make_plane(q):
    for (p, r) in [(3, 2), (3, 3)]:
        if p ** r == q:
            return Plane(Field(p, r))
    return Plane(Field(q, 1))
