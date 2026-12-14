"""Small finite-field toolkit for GF(p^r), elements encoded as integers 0..q-1
(base-p digits = coefficients of the polynomial basis). Tables via numpy."""
import itertools
import numpy as np


def _polymulmod(a, b, mod, p):
    # a, b, mod: coefficient lists, low degree first; mod monic of degree r
    r = len(mod) - 1
    res = [0] * (2 * r)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                res[i + j] = (res[i + j] + ai * bj) % p
    for d in range(2 * r - 1, r - 1, -1):
        c = res[d]
        if c:
            for k in range(r + 1):
                res[d - r + k] = (res[d - r + k] - c * mod[k]) % p
    return res[:r]


class GF:
    def __init__(self, p, r):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        if r == 1:
            self.mod = None
        # find a primitive polynomial
        for tail in itertools.product(range(p), repeat=r):
            mod = list(tail) + [1]
            if r > 1 and mod[0] == 0:
                continue
            # generate powers of x (or of a primitive root if r == 1)
            ok = self._try(mod)
            if ok:
                break
        self.add = np.zeros((q, q), dtype=np.int32)
        dig = np.array([[(e // p ** k) % p for k in range(r)] for e in range(q)])
        w = np.array([p ** k for k in range(r)])
        for a in range(q):
            self.add[a] = ((dig[a] + dig) % p) @ w
        self.neg = (((-dig) % p) @ w).astype(np.int32)
        self.sub = self.add[:, self.neg]
        self.mul = np.zeros((q, q), dtype=np.int32)
        lg = self.log
        for a in range(1, q):
            for b in range(1, q):
                self.mul[a, b] = self.exp[(lg[a] + lg[b]) % (q - 1)]
        self.inv = np.zeros(q, dtype=np.int32)
        for a in range(1, q):
            self.inv[a] = self.exp[(-lg[a]) % (q - 1)]
        self.one = 1
        self.squares = set(int(self.exp[2 * k % (q - 1)]) for k in range(q))
        self.squares.discard(0)

    def _try(self, mod):
        p, r, q = self.p, self.r, self.q
        if r == 1:
            for g in range(2, p) if p > 2 else [1]:
                seen, x = [], 1
                for _ in range(p - 1):
                    seen.append(x)
                    x = x * g % p
                if len(set(seen)) == p - 1:
                    self.exp = np.array(seen + [1] * 0, dtype=np.int32)
                    break
            self.log = np.zeros(q, dtype=np.int64)
            for k, e in enumerate(self.exp):
                self.log[e] = k
            return True
        cur = [1] + [0] * (r - 1)
        x = [0, 1] + [0] * (r - 2)
        seen = []
        for _ in range(q - 1):
            v = sum(c * p ** k for k, c in enumerate(cur))
            seen.append(v)
            cur = _polymulmod(cur, x, mod, p)
        if len(set(seen)) != q - 1:
            return False
        self.mod = mod
        self.exp = np.array(seen, dtype=np.int32)
        self.log = np.zeros(q, dtype=np.int64)
        for k, e in enumerate(seen):
            self.log[e] = k
        return True

    def pw(self, a, n):
        if a == 0:
            return 0 if n > 0 else 1
        return int(self.exp[(int(self.log[a]) * n) % (self.q - 1)])

    def m(self, a, b):
        return int(self.mul[a, b])

    def a(self, a, b):
        return int(self.add[a, b])

    def s(self, a, b):
        return int(self.sub[a, b])

    def is_sq(self, a):
        return a in self.squares


class Plane:
    """PG(2,q): points/lines as normalised triples; helpers for loads."""

    def __init__(self, F):
        self.F = F
        q = F.q
        pts = []
        for x in range(q):
            for y in range(q):
                pts.append((x, y, 1))
        for x in range(q):
            pts.append((x, 1, 0))
        pts.append((1, 0, 0))
        self.pts = pts
        self.idx = {P: i for i, P in enumerate(pts)}
        self.N = len(pts)
        self.P = np.array(pts, dtype=np.int64)

    def norm(self, v):
        F = self.F
        for c in (2, 1, 0):
            if v[c]:
                iv = int(F.inv[v[c]])
                return tuple(F.m(iv, t) for t in v)
        raise ValueError

    def cross(self, u, v):
        F = self.F
        def d(a, b, c, e):
            return F.s(F.m(a, b), F.m(c, e))
        return (d(u[1], v[2], u[2], v[1]), d(u[2], v[0], u[0], v[2]), d(u[0], v[1], u[1], v[0]))

    def line_through(self, u, v):
        return self.norm(self.cross(u, v))

    def on_line(self, L, idxs=None):
        """boolean mask of points (all or subset) on line L=(a,b,c)."""
        F = self.F
        P = self.P if idxs is None else self.P[idxs]
        a, b, c = L
        v = F.add[F.add[F.mul[a, P[:, 0]], F.mul[b, P[:, 1]]], F.mul[c, P[:, 2]]]
        return v == 0

    def loads(self, Sidx):
        """loads of all lines (lines indexed like points, by duality)."""
        F = self.F
        P = self.P[Sidx]
        out = np.zeros(self.N, dtype=np.int32)
        L = self.P
        for k in range(len(Sidx)):
            x, y, z = P[k]
            v = F.add[F.add[F.mul[L[:, 0], x], F.mul[L[:, 1], y]], F.mul[L[:, 2], z]]
            out += (v == 0)
        return out
