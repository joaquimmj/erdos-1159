"""Finite field GF(p^r) and PG(2,q) helpers (python3 + numpy, small q only).

Elements of GF(q) are integers 0..q-1, read as base-p digit vectors
(digit i = coefficient of alpha^i).  Integers 0..p-1 are the prime field.
Points / lines of PG(2,q) are normalised triples; index:
  (x, y, 1) -> x*q + y,   (1, m, 0) -> q*q + m,   (0, 1, 0) -> q*q + q.
A line [a, b, c] means a*X + b*Y + c*Z = 0 and is indexed the same way.
"""
import itertools
import numpy as np


def _polymulmod(a, b, mod, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % p
    n = len(mod) - 1  # mod monic, degree n
    for k in range(len(r) - 1, n - 1, -1):
        c = r[k]
        if c:
            for t in range(n + 1):
                r[k - n + t] = (r[k - n + t] - c * mod[t]) % p
    return (r + [0] * n)[:n]


def _is_irreducible(mod, p):
    n = len(mod) - 1
    # brute force: no root/factor of degree <= n//2 (small n only)
    for d in range(1, n // 2 + 1):
        for coeffs in itertools.product(range(p), repeat=d):
            f = list(coeffs) + [1]
            # polynomial remainder of mod by f
            r = list(mod)
            for k in range(len(r) - 1, d - 1, -1):
                c = r[k]
                if c:
                    for t in range(d + 1):
                        r[k - d + t] = (r[k - d + t] - c * f[t]) % p
            if all(v == 0 for v in r[:d]):
                return False
    return True


class GF:
    def __init__(self, p, r=1):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        if r == 1:
            mod = None
        else:
            for coeffs in itertools.product(range(p), repeat=r):
                mod = list(coeffs) + [1]
                if coeffs[0] and _is_irreducible(mod, p):
                    break
        self.mod = mod
        digits = [[(e // p ** i) % p for i in range(r)] for e in range(q)]
        enc = lambda v: sum(int(c) * p ** i for i, c in enumerate(v))
        self.add = np.zeros((q, q), dtype=np.int32)
        self.mul = np.zeros((q, q), dtype=np.int32)
        for a in range(q):
            for b in range(q):
                self.add[a, b] = enc([(x + y) % p for x, y in zip(digits[a], digits[b])])
                if r == 1:
                    self.mul[a, b] = (a * b) % p
                else:
                    self.mul[a, b] = enc(_polymulmod(digits[a], digits[b], mod, p))
        self.neg = np.array([enc([(-x) % p for x in digits[a]]) for a in range(q)], dtype=np.int32)
        self.sub = self.add[:, self.neg]
        self.inv = np.zeros(q, dtype=np.int32)
        for a in range(1, q):
            self.inv[a] = int(np.where(self.mul[a] == 1)[0][0])
        sq = set(int(self.mul[a, a]) for a in range(1, q))
        self.chi = np.array([0] + [1 if a in sq else -1 for a in range(1, q)], dtype=np.int64)
        self.cbrt_map = {int(self.mul[self.mul[a, a], a]): a for a in range(q)}

    def el(self, n):
        """integer n -> prime-field element"""
        return n % self.p

    def pw(self, a, k):
        res = np.ones_like(np.asarray(a)) if np.ndim(a) else 1
        for _ in range(k):
            res = self.mul[res, a]
        return res


class Plane:
    def __init__(self, F):
        self.F = F
        q = F.q
        self.q = q
        self.n = q * q + q + 1
        pts = []
        for x in range(q):
            for y in range(q):
                pts.append((x, y, 1))
        for m in range(q):
            pts.append((1, m, 0))
        pts.append((0, 1, 0))
        self.pts = np.array(pts, dtype=np.int32)
        # lines: same normalised triples, as dual coordinates
        self.lines = self.pts.copy()
        # incidence: points on each line
        self.line_pts = np.zeros((self.n, q + 1), dtype=np.int32)
        P = self.pts
        for li in range(self.n):
            a, b, c = self.lines[li]
            v = F.add[F.add[F.mul[a, P[:, 0]], F.mul[b, P[:, 1]]], F.mul[c, P[:, 2]]]
            idx = np.nonzero(v == 0)[0]
            assert len(idx) == q + 1
            self.line_pts[li] = idx
        self.pt_lines = np.zeros((self.n, q + 1), dtype=np.int32)
        cnt = np.zeros(self.n, dtype=np.int32)
        for li in range(self.n):
            for pi in self.line_pts[li]:
                self.pt_lines[pi, cnt[pi]] = li
                cnt[pi] += 1

    def index(self, v):
        """normalise a nonzero triple and return its index (points or lines)"""
        F, q = self.F, self.q
        x, y, z = (int(t) for t in v)
        if z:
            iz = F.inv[z]
            return int(F.mul[x, iz]) * q + int(F.mul[y, iz])
        if x:
            return q * q + int(F.mul[y, F.inv[x]])
        assert y
        return q * q + q

    def join(self, i, j):
        F = self.F
        a, b = self.pts[i], self.pts[j]
        c = (F.sub[F.mul[a[1], b[2]], F.mul[a[2], b[1]]],
             F.sub[F.mul[a[2], b[0]], F.mul[a[0], b[2]]],
             F.sub[F.mul[a[0], b[1]], F.mul[a[1], b[0]]])
        return self.index(c)

    def join_table(self, A, B):
        """line index for all pairs (A[i], B[j]) with A[i] != B[j]; -1 on the diagonal"""
        F = self.F
        a = self.pts[np.asarray(A)][:, None, :]
        b = self.pts[np.asarray(B)][None, :, :]
        c0 = F.sub[F.mul[a[..., 1], b[..., 2]], F.mul[a[..., 2], b[..., 1]]]
        c1 = F.sub[F.mul[a[..., 2], b[..., 0]], F.mul[a[..., 0], b[..., 2]]]
        c2 = F.sub[F.mul[a[..., 0], b[..., 1]], F.mul[a[..., 1], b[..., 0]]]
        q = self.q
        out = np.full(c0.shape, -1, dtype=np.int64)
        z = c2 != 0
        iz = F.inv[c2]
        out[z] = (F.mul[c0, iz] * q + F.mul[c1, iz])[z]
        x = (~z) & (c0 != 0)
        out[x] = q * q + F.mul[c1, F.inv[c0]][x]
        y = (~z) & (c0 == 0) & (c1 != 0)
        out[y] = q * q + q
        return out


def cubic_eval(F, coeffs, P):
    """coeffs: dict {(i,j,k): c} for X^i Y^j Z^k; P: array (...,3)"""
    P = np.asarray(P)
    out = np.zeros(P.shape[:-1], dtype=np.int32)
    for (i, j, k), c in coeffs.items():
        t = np.full(P.shape[:-1], c, dtype=np.int32)
        for _ in range(i):
            t = F.mul[t, P[..., 0]]
        for _ in range(j):
            t = F.mul[t, P[..., 1]]
        for _ in range(k):
            t = F.mul[t, P[..., 2]]
        out = F.add[out, t]
    return out


def line_discriminants(Pl, coeffs):
    """discriminant of the binary cubic cut on each line (0 = non-transverse).
    Uses g(s,t) = F(sA+tB), A,B two points of the line; needs p != 2."""
    F = Pl.F
    A = Pl.pts[Pl.line_pts[:, 0]]
    B = Pl.pts[Pl.line_pts[:, 1]]
    def comb(s, t):
        return np.stack([F.add[F.mul[s, A[:, i]], F.mul[t, B[:, i]]] for i in range(3)], axis=-1)
    one, m1 = 1, int(F.neg[1])
    a = cubic_eval(F, coeffs, comb(one, 0))
    d = cubic_eval(F, coeffs, comb(0, one))
    g11 = cubic_eval(F, coeffs, comb(one, one))
    g1m = cubic_eval(F, coeffs, comb(one, m1))
    bpc = F.sub[F.sub[g11, a], d]            # b + c
    cmb = F.add[F.sub[g1m, a], d]            # c - b
    inv2 = F.inv[2]
    c = F.mul[F.add[bpc, cmb], inv2]
    b = F.sub[bpc, c]
    M = F.mul
    e = F.el
    t1 = M[M[b, b], M[c, c]]
    t2 = M[e(4), M[a, M[c, M[c, c]]]]
    t3 = M[e(4), M[M[b, M[b, b]], d]]
    t4 = M[e(27), M[M[a, a], M[d, d]]]
    t5 = M[e(18), M[M[a, b], M[c, d]]]
    disc = F.add[F.sub[F.sub[F.sub[t1, t2], t3], t4], t5]
    return disc
