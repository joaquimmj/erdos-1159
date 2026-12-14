"""PG(2,q) incidence for q a prime power (q <= ~32), via explicit GF(q) tables."""
import itertools, numpy as np

def factor_pp(q):
    for p in range(2, q + 1):
        if q % p == 0:
            r, t = 0, q
            while t % p == 0:
                t //= p; r += 1
            assert t == 1, "q must be a prime power"
            return p, r

def gf_tables(q):
    p, r = factor_pp(q)
    if r == 1:
        a = np.arange(q)
        return (a[:, None] + a[None, :]) % q, (a[:, None] * a[None, :]) % q
    # elements = coefficient vectors (base p digits); find irreducible monic of degree r
    def polymulmod(u, v, f):
        prod = [0] * (2 * r - 1)
        for i, ui in enumerate(u):
            for j, vj in enumerate(v):
                prod[i + j] = (prod[i + j] + ui * vj) % p
        for d in range(2 * r - 2, r - 1, -1):
            c = prod[d]
            if c:
                for k in range(r + 1):
                    prod[d - r + k] = (prod[d - r + k] - c * f[k]) % p
        return prod[:r]
    digits = lambda x: [(x // p ** i) % p for i in range(r)]
    num = lambda v: sum(c * p ** i for i, c in enumerate(v))
    for tail in itertools.product(range(p), repeat=r):
        f = list(tail) + [1]
        if f[0] == 0:
            continue
        # irreducible iff no zero divisors: check x^(q) structure by brute force mult table
        M = np.zeros((q, q), dtype=int)
        ok = True
        for x in range(q):
            for y in range(q):
                M[x, y] = num(polymulmod(digits(x), digits(y), f))
        for x in range(1, q):
            if 0 in M[x, 1:]:
                ok = False; break
        if ok:
            A = np.array([[num([(a + b) % p for a, b in zip(digits(x), digits(y))]) for y in range(q)] for x in range(q)])
            return A, M
    raise ValueError

class Plane:
    def __init__(self, q):
        self.q = q
        A, M = gf_tables(q)
        pts = []
        for x in range(q):
            for y in range(q):
                pts.append((1, x, y))
        for y in range(q):
            pts.append((0, 1, y))
        pts.append((0, 0, 1))
        self.pts = pts
        N = len(pts)
        self.N = N
        inc = np.zeros((N, N), dtype=bool)  # inc[line, point], lines indexed like points (dual coords)
        if factor_pp(q)[1] == 1:
            Pm = np.array(pts, dtype=np.int64)
            inc = (Pm @ Pm.T) % q == 0
        for i, u in (enumerate(pts) if factor_pp(q)[1] > 1 else []):
            for j, v in enumerate(pts):
                s = 0
                for a, b in zip(u, v):
                    s = A[s, M[a, b]]
                inc[i, j] = (s == 0)
        self.inc = inc
        self.lines = [np.flatnonzero(inc[i]) for i in range(N)]
        assert all(len(L) == q + 1 for L in self.lines)
        self.meet = {}
    def meetpt(self, L, M):
        key = (L, M) if L < M else (M, L)
        if key not in self.meet:
            c = np.flatnonzero(self.inc[L] & self.inc[M])
            assert len(c) == 1
            self.meet[key] = int(c[0])
        return self.meet[key]
