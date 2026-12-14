"""Finite projective planes PG(2,q) (q prime, or q = 9, 27, 243 via tables), Singer cycle, torus frames.

Everything is table-based so that prime and prime-power fields share one code path.
Field elements are integers 0..q-1; for q = p^r an element is sum d_i p^i <-> polynomial sum d_i X^i.
"""
import numpy as np
from functools import lru_cache

IRRED = {9: (3, [2, 2, 1]), 27: (3, [1, 2, 0, 1]), 243: (3, [1, 2, 0, 0, 0, 1])}
# monic irreducible polynomials, coefficients low->high: 9: X^2+2X+2 ; 27: X^3+2X+1 ; 243: X^5+2X+1


def _is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


class Field:
    def __init__(self, q):
        self.q = q
        if _is_prime(q):
            self.p, self.r = q, 1
            a = np.arange(q)
            self.add = (a[:, None] + a[None, :]) % q
            self.mul = (a[:, None] * a[None, :]) % q
        else:
            p, poly = IRRED[q]
            r = len(poly) - 1
            self.p, self.r = p, r
            digits = np.array([[(e // p ** i) % p for i in range(r)] for e in range(q)])
            pw = p ** np.arange(r)
            self.add = ((digits[:, None, :] + digits[None, :, :]) % p) @ pw
            mul = np.zeros((q, q), dtype=np.int64)
            for a in range(q):
                for b in range(q):
                    prod = [0] * (2 * r - 1)
                    for i in range(r):
                        for j in range(r):
                            prod[i + j] += digits[a][i] * digits[b][j]
                    for k in range(2 * r - 2, r - 1, -1):
                        c = prod[k] % p
                        if c:
                            for i in range(r + 1):
                                prod[k - r + i] -= c * poly[i]
                    mul[a, b] = sum((prod[i] % p) * p ** i for i in range(r))
            self.mul = mul
        q = self.q
        self.neg = np.array([int(np.where(self.add[a] == 0)[0][0]) for a in range(q)])
        self.inv = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.inv[a] = int(np.where(self.mul[a] == 1)[0][0])
        # primitive element and discrete log
        n = q - 1
        for g in range(2, q) if q > 2 else [1]:
            x, seen = 1, 0
            ok = True
            for k in range(1, n):
                x = self.mul[x, g]
                if x == 1:
                    ok = False
                    break
            if ok:
                break
        self.gen = g
        self.exp = np.zeros(n, dtype=np.int64)
        self.log = -np.ones(q, dtype=np.int64)
        x = 1
        for k in range(n):
            self.exp[k] = x
            self.log[x] = k
            x = self.mul[x, g]

    def sub(self, a, b):
        return self.add[a, self.neg[b]]


class Plane:
    def __init__(self, q):
        self.q = q
        F = self.F = Field(q)
        self.N = N = q * q + q + 1
        # point coordinates in normalised form
        pts = []
        for y in range(q):
            for z in range(q):
                pts.append((1, y, z))
        for z in range(q):
            pts.append((0, 1, z))
        pts.append((0, 0, 1))
        self.pts = np.array(pts, dtype=np.int64)
        # lines: same labels (a,b,c) ; points on line
        Lp = np.zeros((N, q + 1), dtype=np.int64)
        tvals = np.arange(q)
        for li, (a, b, c) in enumerate(pts):
            if a == 1:
                u = (F.neg[b], 1, 0)
                v = (F.neg[c], 0, 1)
            elif b == 1:
                u = (1, 0, 0)
                v = (0, F.neg[c], 1)
            else:
                u = (1, 0, 0)
                v = (0, 1, 0)
            X = F.add[F.mul[tvals, u[0]], v[0]]
            Y = F.add[F.mul[tvals, u[1]], v[1]]
            Z = F.add[F.mul[tvals, u[2]], v[2]]
            Lp[li, :q] = self.index(X, Y, Z)
            Lp[li, q] = self.index(np.array([u[0]]), np.array([u[1]]), np.array([u[2]]))[0]
        self.Lp = Lp
        # point -> lines
        Pl = [[] for _ in range(N)]
        for li in range(N):
            for pi in Lp[li]:
                Pl[pi].append(li)
        self.Pl = np.array(Pl, dtype=np.int64)
        assert self.Pl.shape == (N, q + 1)

    def index(self, X, Y, Z):
        F, q = self.F, self.q
        X, Y, Z = np.asarray(X), np.asarray(Y), np.asarray(Z)
        lead = np.where(X != 0, X, np.where(Y != 0, Y, Z))
        il = F.inv[lead]
        x, y, z = F.mul[X, il], F.mul[Y, il], F.mul[Z, il]
        return np.where(X != 0, y * q + z, np.where(Y != 0, q * q + z, q * q + q))

    def loads(self, S):
        ind = np.zeros(self.N, dtype=np.int64)
        ind[np.asarray(S)] = 1
        return ind[self.Lp].sum(axis=1)

    # ---------- coordinate frames -----------
    def frame_coords(self, V):
        """V = three point indices (non-collinear). Returns (x', y', z') of every point in the frame where
        V[0],V[1],V[2] become (1:0:0),(0:1:0),(0:0:1)."""
        F = self.F
        M = self.pts[np.asarray(V)].T  # columns
        inv = mat_inv3(F, M)
        P = self.pts
        out = []
        for i in range(3):
            acc = np.zeros(self.N, dtype=np.int64)
            for j in range(3):
                acc = F.add[acc, F.mul[inv[i, j], P[:, j]]]
            out.append(acc)
        return out

    def collinear(self, a, b, c):
        la = set(self.Pl[a]) & set(self.Pl[b])
        return c in set(self.Lp[list(la)[0]])


def mat_inv3(F, M):
    M = [[int(M[i, j]) for j in range(3)] for i in range(3)]
    mul, add, neg = F.mul, F.add, F.neg

    def m(a, b):
        return int(mul[a, b])

    def s(a, b):
        return int(add[a, neg[b]])
    cof = [[0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            r = [k for k in range(3) if k != i]
            c = [k for k in range(3) if k != j]
            d = s(m(M[r[0]][c[0]], M[r[1]][c[1]]), m(M[r[0]][c[1]], M[r[1]][c[0]]))
            cof[i][j] = d if (i + j) % 2 == 0 else int(neg[d])
    det = 0
    for j in range(3):
        det = int(add[det, m(M[0][j], cof[0][j])])
    assert det != 0, "singular frame"
    di = int(F.inv[det])
    return np.array([[m(cof[j][i], di) for j in range(3)] for i in range(3)], dtype=np.int64)


def singer_labels(P, seed=1):
    """Return array lab[point] in Z_N from a Singer cycle (X acting on GF(q)[X]/(cubic))."""
    F, q, N = P.F, P.q, P.N
    rng = np.random.default_rng(seed)
    while True:
        a, b, c = (int(x) for x in rng.integers(0, q, 3))
        if c == 0:
            continue
        # X^3 = a X^2 + b X + c ; check no root: t^3 - a t^2 - b t - c != 0
        ok = True
        for t in range(q):
            t2 = F.mul[t, t]
            t3 = F.mul[t2, t]
            v = F.sub(F.sub(F.sub(t3, F.mul[a, t2]), F.mul[b, t]), c)
            if v == 0:
                ok = False
                break
        if not ok:
            continue
        lab = -np.ones(N, dtype=np.int64)
        c0, c1, c2 = 1, 0, 0
        good = True
        for k in range(N):
            idx = int(P.index(np.array([c0]), np.array([c1]), np.array([c2]))[0])
            if lab[idx] >= 0:
                good = False
                break
            lab[idx] = k
            c0, c1, c2 = int(F.mul[c2, c]), int(F.add[c0, F.mul[c2, b]]), int(F.add[c1, F.mul[c2, a]])
        if good:
            return lab


@lru_cache(maxsize=None)
def cyclic_subgroups(n):
    """All cyclic subgroups of Z_n^2: returns (orders, concat element-index array, segment starts)."""
    seen = {}
    for v1 in range(n):
        for v2 in range(n):
            if v1 == 0 and v2 == 0:
                continue
            from math import gcd
            g = gcd(gcd(v1, v2), n)
            m = n // g
            best = None
            for k in range(1, m):
                if gcd(k, m) == 1:
                    w = ((k * v1) % n) * n + (k * v2) % n
                    if best is None or w < best:
                        best = w
            seen.setdefault(best, m)
    orders, idx, starts = [], [], []
    pos = 0
    for w, m in seen.items():
        v1, v2 = divmod(w, n)
        el = [((k * v1) % n) * n + (k * v2) % n for k in range(m)]
        starts.append(pos)
        idx.extend(el)
        pos += m
        orders.append(m)
    return np.array(orders), np.array(idx), np.array(starts)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]
