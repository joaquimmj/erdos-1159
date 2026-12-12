"""Small finite fields GF(p^r) and the plane PG(2,q).  Elements are ints 0..q-1 (base-p digits =
polynomial coefficients, so addition is digit-wise mod p)."""
import itertools
import numpy as np

IRRED = {(3, 2): [2, 2, 1], (3, 3): [1, 2, 0, 1], (2, 2): [1, 1, 1], (5, 2): [2, 1, 1]}  # low degree first, monic


class GF:
    def __init__(self, p, r=1):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        dig = lambda a: [(a // p ** i) % p for i in range(r)]
        und = lambda d: sum(c * p ** i for i, c in enumerate(d))
        self.add = np.zeros((q, q), dtype=np.int64)
        for a in range(q):
            for b in range(q):
                self.add[a, b] = und([(x + y) % p for x, y in zip(dig(a), dig(b))])
        self.neg = np.array([und([(-x) % p for x in dig(a)]) for a in range(q)])
        # multiplication
        self.mul = np.zeros((q, q), dtype=np.int64)
        if r == 1:
            for a in range(q):
                self.mul[a] = (a * np.arange(q)) % p
        else:
            mod = IRRED[(p, r)]
            def pm(a, b):
                da, db = dig(a), dig(b)
                prod = [0] * (2 * r - 1)
                for i, x in enumerate(da):
                    for j, y in enumerate(db):
                        prod[i + j] = (prod[i + j] + x * y) % p
                for k in range(2 * r - 2, r - 1, -1):
                    c = prod[k]
                    if c:
                        for i in range(r + 1):
                            prod[k - r + i] = (prod[k - r + i] - c * mod[i]) % p
                return und(prod[:r])
            for a in range(q):
                for b in range(q):
                    self.mul[a, b] = pm(a, b)
        self.inv = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.inv[a] = int(np.where(self.mul[a] == 1)[0][0])
        # sanity: field
        assert all(self.inv[a] for a in range(1, q))

    def sub(self, a, b):
        return self.add[a, self.neg[b]]

    def pw(self, a, e):
        r = 1
        for _ in range(e):
            r = self.mul[r, a]
        return r


class Plane:
    """PG(2,q): normalised points and lines (as coordinate triples), incidence matrix."""
    def __init__(self, F):
        self.F = F
        q = F.q
        pts = []
        for a in range(q):
            for b in range(q):
                pts.append((a, b, 1))
        for a in range(q):
            pts.append((a, 1, 0))
        pts.append((1, 0, 0))
        self.pts = pts
        self.idx = {P: i for i, P in enumerate(pts)}
        self.lines = list(pts)  # same normalisation for dual coordinates
        n = len(pts)
        P = np.array(pts)
        M = np.zeros((n, n), dtype=bool)
        for j, L in enumerate(self.lines):
            v = F.add[F.add[F.mul[P[:, 0], L[0]], F.mul[P[:, 1], L[1]]], F.mul[P[:, 2], L[2]]]
            M[:, j] = (v == 0)
        self.inc = M  # inc[point, line]

    def normalise(self, v):
        F = self.F
        for k in (2, 1, 0):
            if v[k]:
                i = F.inv[v[k]]
                return tuple(int(F.mul[x, i]) for x in v)
        raise ValueError

    def loads(self, S):
        x = np.zeros(len(self.pts), dtype=bool)
        x[list(S)] = True
        return self.inc[x].sum(axis=0)


def read_witness(path):
    out = []
    for line in open(path):
        if line.startswith('#') or not line.strip():
            continue
        out.append(tuple(int(t) for t in line.split()))
    return out
