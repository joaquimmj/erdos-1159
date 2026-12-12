"""Finite fields GF(p) and GF(3^r) (r = 2, 3) and the plane PG(2,q).

Elements of GF(3^r) are integers 0..q-1 read as base-3 digit vectors
(digit i = coefficient of t^i), modulo t^2 = t + 1 (q = 9) or t^3 = t + 2 (q = 27)
(-> t^3 - t - 2 = t^3 + 2t + 1, irreducible over F_3).
Addition is digit-wise mod 3, so the additive group is F_3^r with the obvious coordinates.
"""
import itertools
import numpy as np


class Field:
    def __init__(self, q):
        self.q = q
        if q in (9, 27):
            self.p, self.r = 3, (2 if q == 9 else 3)
            # reduction: t^r = sum red[i] t^i
            red = [1, 1] if q == 9 else [2, 1, 0]
            def digits(a):
                return [(a // 3 ** i) % 3 for i in range(self.r)]
            def undig(v):
                return sum(int(v[i]) % 3 * 3 ** i for i in range(self.r))
            def pmul(a, b):
                A, B = digits(a), digits(b)
                prod = [0] * (2 * self.r - 1)
                for i in range(self.r):
                    for j in range(self.r):
                        prod[i + j] += A[i] * B[j]
                for k in range(2 * self.r - 2, self.r - 1, -1):
                    c = prod[k]
                    prod[k] = 0
                    for i in range(self.r):
                        prod[k - self.r + i] += c * red[i]
                return undig(prod[: self.r])
            self.add = np.array([[undig([x + y for x, y in zip(digits(a), digits(b))]) for b in range(q)] for a in range(q)])
            self.mul = np.array([[pmul(a, b) for b in range(q)] for a in range(q)])
            self.digits = np.array([digits(a) for a in range(q)])
        else:
            self.p, self.r = q, 1
            ar = np.arange(q)
            self.add = (ar[:, None] + ar[None, :]) % q
            self.mul = (ar[:, None] * ar[None, :]) % q
            self.digits = ar[:, None]
        self.neg = np.array([int(np.where(self.add[a] == 0)[0][0]) for a in range(q)])
        self.inv = np.zeros(q, dtype=int)
        for a in range(1, q):
            self.inv[a] = int(np.where(self.mul[a] == 1)[0][0])
        # sanity: field axioms on a sample
        for a in range(1, q):
            assert len(set(self.mul[a])) == q


class Plane:
    """PG(2,q). Points and lines are normalised triples; inc[l] = array of point indices on line l."""

    def __init__(self, q):
        F = Field(q)
        self.F, self.q = F, q
        pts = []
        for x in range(q):
            for y in range(q):
                pts.append((x, y, 1))
        for x in range(q):
            pts.append((x, 1, 0))
        pts.append((1, 0, 0))
        self.pts = pts
        self.pidx = {P: i for i, P in enumerate(pts)}
        self.lines = list(pts)  # same normal forms for line coordinates [a,b,c]
        n = len(pts)
        self.n = n
        A, M = F.add, F.mul
        P = np.array(pts)
        inc = []
        for (a, b, c) in self.lines:
            v = A[A[M[a, P[:, 0]], M[b, P[:, 1]]], M[c, P[:, 2]]]
            idx = np.where(v == 0)[0]
            assert len(idx) == q + 1
            inc.append(idx)
        self.inc = np.array(inc)  # n x (q+1)
        self.Imat = np.zeros((n, n), dtype=np.int8)
        for l, idx in enumerate(self.inc):
            self.Imat[l, idx] = 1

    def loads(self, Sbool):
        return self.Imat @ Sbool.astype(np.int32)

    def normalise(self, v):
        F = self.F
        v = [int(x) for x in v]
        for i in (2, 1, 0):
            if v[i] != 0:
                s = F.inv[v[i]]
                w = tuple(int(F.mul[s, x]) for x in v)
                return w
        raise ValueError

    def affine_part(self, S, linf):
        """Apply a collineation sending line linf=[a,b,c] to z=0; return affine point list (x,y) of S and the
        number of points of S on linf."""
        F, q = self.F, self.q
        a, b, c = self.lines[linf]
        # choose rows r1, r2 so that [r1; r2; (a,b,c)] is invertible: brute force small search
        cand = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
        def det3(m):
            A, M, N = F.add, F.mul, F.neg
            def mm(x, y):
                return int(M[x, y])
            def ad(*xs):
                s = 0
                for x in xs:
                    s = int(A[s, x])
                return s
            t1 = mm(m[0][0], ad(mm(m[1][1], m[2][2]), N[mm(m[1][2], m[2][1])]))
            t2 = mm(m[0][1], ad(mm(m[1][0], m[2][2]), N[mm(m[1][2], m[2][0])]))
            t3 = mm(m[0][2], ad(mm(m[1][0], m[2][1]), N[mm(m[1][1], m[2][0])]))
            return ad(t1, N[t2], t3)
        rows = None
        for r1, r2 in itertools.permutations(cand, 2):
            if det3([r1, r2, (a, b, c)]) != 0:
                rows = (r1, r2)
                break
        A, M = F.add, F.mul
        out, ninf = [], 0
        for i in S:
            P = self.pts[i]
            def dot(r):
                s = 0
                for x, y in zip(r, P):
                    s = int(A[s, M[x, y]])
                return s
            z = dot((a, b, c))
            if z == 0:
                ninf += 1
                continue
            zi = F.inv[z]
            out.append((int(M[dot(rows[0]), zi]), int(M[dot(rows[1]), zi])))
        return out, ninf
