"""Pencils of plane cubics over F_q and the chord-tangent group law on their smooth members.

Field elements are integers 0..q-1. For q prime they are residues; for q = 3^r they are base-3
digit vectors of polynomials modulo a fixed irreducible polynomial. Everything is plain Python /
numpy, single process.

Main objects
  Field(q)                    add/mul/neg/inv tables
  Plane(F)                    points, lines, incidence lists
  Pencil(F, P, Fc, Gc)        member t of every point (t in F_q, q means infinity, -1 = base point)
  smooth members, group law third(P,Q) and translation tau_g(X) = O*(X*g)
"""
import random
import numpy as np


def _poly_mulmod(a, b, mod, p):
    # a, b, mod: coefficient lists (low degree first); mod monic of degree r
    r = len(mod) - 1
    res = [0] * (2 * r - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] = (res[i + j] + x * y) % p
    for d in range(len(res) - 1, r - 1, -1):
        c = res[d]
        if c:
            for k in range(r + 1):
                res[d - r + k] = (res[d - r + k] - c * mod[k]) % p
    return res[:r]


class Field:
    IRRED = {9: (3, [1, 0, 1]), 27: (3, [1, 2, 0, 1]), 25: (5, [2, 0, 1]), 49: (7, [3, 0, 1])}

    def __init__(self, q):
        self.q = q
        if q in self.IRRED:
            p, mod = self.IRRED[q]
            r = len(mod) - 1
            self.p = p

            def vec(n):
                return [(n // p ** i) % p for i in range(r)]

            def num(v):
                return sum(c * p ** i for i, c in enumerate(v))

            add = np.zeros((q, q), dtype=np.int64)
            mul = np.zeros((q, q), dtype=np.int64)
            for a in range(q):
                va = vec(a)
                for b in range(q):
                    vb = vec(b)
                    add[a, b] = num([(x + y) % p for x, y in zip(va, vb)])
                    mul[a, b] = num(_poly_mulmod(va, vb, mod, p))
        else:
            self.p = q
            ar = np.arange(q)
            add = (ar[:, None] + ar[None, :]) % q
            mul = (ar[:, None] * ar[None, :]) % q
        self.add_t = add
        self.mul_t = mul
        self.neg_t = np.array([int(np.where(add[a] == 0)[0][0]) for a in range(q)])
        inv = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            inv[a] = int(np.where(mul[a] == 1)[0][0])
        self.inv_t = inv
        # python lists for scalar speed
        self.A = add.tolist()
        self.M = mul.tolist()
        self.N = self.neg_t.tolist()
        self.I = inv.tolist()
        # verify field axioms on a sample
        for _ in range(200):
            a, b, c = (random.randrange(q) for _ in range(3))
            assert self.M[a][self.A[b][c]] == self.A[self.M[a][b]][self.M[a][c]]
            assert self.M[a][self.M[b][c]] == self.M[self.M[a][b]][c]

    def sub(self, a, b):
        return self.A[a][self.N[b]]

    def intmul(self, n, a):
        r = 0
        for _ in range(n % self.p):
            r = self.A[r][a]
        return r


class Plane:
    def __init__(self, F):
        self.F = F
        q = F.q
        pts = []
        for y in range(q):
            for z in range(q):
                pts.append((1, y, z))
        for z in range(q):
            pts.append((0, 1, z))
        pts.append((0, 0, 1))
        self.pts = pts
        self.n = len(pts)
        self.idx = {pt: i for i, pt in enumerate(pts)}
        self.P = np.array(pts, dtype=np.int64)
        self._lines()

    def norm(self, v):
        F = self.F
        for c in v:
            if c:
                ic = F.I[c]
                return tuple(F.M[ic][x] for x in v)
        raise ValueError("zero vector")

    def dot(self, u, v):
        F = self.F
        s = 0
        for a, b in zip(u, v):
            s = F.A[s][F.M[a][b]]
        return s

    def _lines(self):
        # lines have the same coordinates as points (duality); points of line L: P.L = 0
        F = self.F
        P = self.P
        M, A = F.mul_t, F.add_t
        dots = None
        self.line_pts = []
        for L in self.pts:
            d = A[A[M[P[:, 0], L[0]], M[P[:, 1], L[1]]], M[P[:, 2], L[2]]]
            self.line_pts.append(np.nonzero(d == 0)[0])
        assert all(len(l) == F.q + 1 for l in self.line_pts)


def monomials():
    return [(i, j, 3 - i - j) for i in range(4) for j in range(4 - i)]


class Cubic:
    """coefficients as dict monomial -> field element"""

    def __init__(self, F, coef):
        self.F = F
        self.coef = {m: c for m, c in coef.items() if c}

    def __call__(self, v):
        F = self.F
        s = 0
        for (i, j, k), c in self.coef.items():
            t = c
            for _ in range(i):
                t = F.M[t][v[0]]
            for _ in range(j):
                t = F.M[t][v[1]]
            for _ in range(k):
                t = F.M[t][v[2]]
            s = F.A[s][t]
        return s

    def lin(self, other, t):
        F = self.F
        keys = set(self.coef) | set(other.coef)
        return Cubic(F, {m: F.A[self.coef.get(m, 0)][F.M[t][other.coef.get(m, 0)]] for m in keys})

    def grad(self, v):
        F = self.F
        g = [0, 0, 0]
        for (i, j, k), c in self.coef.items():
            e = (i, j, k)
            for d in range(3):
                if e[d] == 0:
                    continue
                t = F.intmul(e[d], c)
                for dd in range(3):
                    ex = e[dd] - (1 if dd == d else 0)
                    for _ in range(ex):
                        t = F.M[t][v[dd]]
                g[d] = F.A[g[d]][t]
        return g

    def values(self, P):
        F = self.F
        M, A = F.mul_t, F.add_t
        s = np.zeros(len(P), dtype=np.int64)
        for (i, j, k), c in self.coef.items():
            t = np.full(len(P), c, dtype=np.int64)
            for _ in range(i):
                t = M[t, P[:, 0]]
            for _ in range(j):
                t = M[t, P[:, 1]]
            for _ in range(k):
                t = M[t, P[:, 2]]
            s = A[s, t]
        return s


def hesse_pair(F):
    one = 1
    Fc = Cubic(F, {(3, 0, 0): one, (0, 3, 0): one, (0, 0, 3): one})
    Gc = Cubic(F, {(1, 1, 1): one})
    return Fc, Gc


def random_cubic(F, rng):
    return Cubic(F, {m: rng.randrange(F.q) for m in monomials()})


class Pencil:
    """members E_t : Fc + t*Gc = 0 (t in F_q), E_inf : Gc = 0 (encoded t = q)."""

    def __init__(self, plane, Fc, Gc):
        self.pl = plane
        F = plane.F
        self.F = F
        q = F.q
        self.Fc, self.Gc = Fc, Gc
        fv = Fc.values(plane.P)
        gv = Gc.values(plane.P)
        t = np.full(plane.n, -1, dtype=np.int64)
        nz = gv != 0
        # t = -F/G
        t[nz] = F.mul_t[F.neg_t[fv[nz]], F.inv_t[gv[nz]]]
        t[(~nz) & (fv != 0)] = q
        self.t = t
        self.base = np.nonzero(t == -1)[0]
        self.members = {}
        for tt in range(q + 1):
            self.members[tt] = np.nonzero(t == tt)[0]
        self.smooth = {}
        self._classify()

    def member_cubic(self, tt):
        q = self.F.q
        if tt == q:
            return self.Gc
        return self.Fc.lin(self.Gc, tt)

    def _classify(self):
        pl = self.pl
        q = self.F.q
        contains_line = set()
        for L in pl.line_pts:
            tv = self.t[L]
            tv = tv[tv >= 0]
            if len(tv) and (tv == tv[0]).all() and len(tv) + 0 >= 1:
                # all non-base points on one member: line contained in that member
                contains_line.add(int(tv[0]))
        self.contains_line = contains_line
        for tt in range(q + 1):
            C = self.member_cubic(tt)
            pts = list(self.members[tt]) + list(self.base)
            sing = False
            for i in pts:
                v = pl.pts[i]
                if C(v) == 0 and C.grad(v) == [0, 0, 0]:
                    sing = True
                    break
            self.smooth[tt] = (not sing) and (tt not in contains_line)


class Group:
    """chord-tangent group on a smooth member E (list of point indices incl. base points)."""

    def __init__(self, plane, C, ptidx, origin=None):
        self.pl = plane
        self.C = C
        self.F = plane.F
        self.ptidx = list(ptidx)
        self.ptset = set(self.ptidx)
        self.O = self.ptidx[0] if origin is None else origin
        self.cache = {}

    def third(self, i, j):
        key = (i, j) if i <= j else (j, i)
        r = self.cache.get(key)
        if r is not None:
            return r
        F, pl, C = self.F, self.pl, self.C
        P = pl.pts[i]
        if i != j:
            Q = pl.pts[j]
            b = pl.dot(C.grad(P), Q)
            c = pl.dot(C.grad(Q), P)
            if b == 0 and c == 0:
                raise RuntimeError("line in curve")
            v = tuple(F.sub(F.M[c][x], F.M[b][y]) for x, y in zip(P, Q))
        else:
            L = C.grad(P)
            # a point Y != P on the tangent line
            Y = None
            for k in pl.line_pts[pl.idx[pl.norm(L)]]:
                if k != i:
                    Y = pl.pts[k]
                    break
            c = pl.dot(C.grad(Y), P)
            d = C(Y)
            v = tuple(F.sub(F.M[d][x], F.M[c][y]) for x, y in zip(P, Y))
        r = pl.idx[pl.norm(v)]
        assert r in self.ptset, "third point off curve"
        self.cache[key] = r
        return r

    def add(self, i, j):
        return self.third(self.O, self.third(i, j))

    def orbit(self, g, start=None):
        x = self.O if start is None else start
        orb = [x]
        while True:
            x = self.add(x, g)
            if x == orb[0]:
                return orb
            orb.append(x)

    def cyclic_subgroup(self, m, rng, tries=12):
        """element h of order d with d the largest divisor <= m found among random cyclic subgroups."""
        best = (1, self.O)
        for _ in range(tries):
            g = rng.choice(self.ptidx)
            orb = self.orbit(g)
            n = len(orb)
            for d in range(min(m, n), 0, -1):
                if n % d == 0:
                    if d > best[0]:
                        best = (d, orb[n // d])
                    break
            if best[0] == m:
                break
        return best

    def cosets(self, h):
        seen = set()
        out = []
        for x in self.ptidx:
            if x in seen:
                continue
            orb = self.orbit(h, start=x)
            for y in orb:
                seen.add(y)
            out.append(orb)
        return out
