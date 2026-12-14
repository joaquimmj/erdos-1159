"""Small finite-field and PG(2,q) helpers (q prime or a power of a small prime), tables as numpy arrays."""
import math, itertools
import numpy as np

def field(q):
    p = next(d for d in range(2, q + 1) if q % d == 0)
    r = round(math.log(q, p)); assert p ** r == q
    if r == 1:
        a = np.arange(q)
        return p, (a[:, None] + a[None, :]) % q, (a[:, None] * a[None, :]) % q
    # GF(p^r): elements = integers with base-p digits = coefficients; find a primitive polynomial
    def to_v(n): return [(n // p ** i) % p for i in range(r)]
    def to_n(v): return sum(c * p ** i for i, c in enumerate(v))
    for tail in itertools.product(range(p), repeat=r):
        if tail[0] == 0: continue
        mod = list(tail)            # x^r = -(mod_0 + ... + mod_{r-1} x^{r-1}) ... use x^r = sum c_i x^i
        def mulv(u, v):
            res = [0] * (2 * r - 1)
            for i, a in enumerate(u):
                for j, b in enumerate(v):
                    res[i + j] = (res[i + j] + a * b) % p
            for k in range(2 * r - 2, r - 1, -1):
                c = res[k]; res[k] = 0
                for i in range(r):
                    res[k - r + i] = (res[k - r + i] + c * mod[i]) % p
            return res[:r]
        # check x has order q-1
        x = to_v(p); cur = to_v(1); order = None
        for k in range(1, q):
            cur = mulv(cur, x)
            if to_n(cur) == 1: order = k; break
        if order == q - 1: break
    ADD = np.zeros((q, q), dtype=np.int64); MUL = np.zeros((q, q), dtype=np.int64)
    V = [to_v(n) for n in range(q)]
    for a in range(q):
        for b in range(q):
            ADD[a, b] = to_n([(V[a][i] + V[b][i]) % p for i in range(r)])
            MUL[a, b] = to_n(mulv(V[a], V[b]))
    return p, ADD, MUL

class Plane:
    def __init__(self, q):
        self.q = q
        self.p, self.ADD, self.MUL = field(q)
        q_ = q
        self.INV = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.INV[a] = int(np.where(self.MUL[a] == 1)[0][0])
        self.NEG = np.array([int(np.where(self.ADD[a] == 0)[0][0]) for a in range(q)])
        # primitive element
        for g in range(2 if q > 2 else 1, q):
            x, k = g, 1
            while x != 1:
                x = self.MUL[x, g]; k += 1
            if k == q - 1: break
        self.g = g
        self.POW = np.zeros(q - 1, dtype=np.int64); x = 1
        for k in range(q - 1):
            self.POW[k] = x; x = self.MUL[x, g]
        self.LOG = np.full(q, -1, dtype=np.int64); self.LOG[self.POW] = np.arange(q - 1)
        pts = [(x, y, 1) for x in range(q) for y in range(q)] + [(1, y, 0) for y in range(q)] + [(0, 1, 0)]
        self.pts = pts
        self.pidx = {P: i for i, P in enumerate(pts)}
        self.N = len(pts)
        # lines with the same normalisation; incidence lists
        lines = pts
        self.lines = lines
        inc = [[] for _ in lines]
        A = self.ADD; M = self.MUL
        for li, (u, v, w) in enumerate(lines):
            for pi, (x, y, z) in enumerate(pts):
                if A[A[M[u, x], M[v, y]], M[w, z]] == 0:
                    inc[li].append(pi)
        self.inc = [np.array(l) for l in inc]
        self.ptlines = [[] for _ in pts]
        for li, l in enumerate(self.inc):
            for pi in l: self.ptlines[pi].append(li)

    def norm(self, P):
        x, y, z = P
        for c in (z, x, y):
            if c:
                i = self.INV[c]
                return (int(self.MUL[x, i]), int(self.MUL[y, i]), int(self.MUL[z, i]))
        raise ValueError

    def diag_perm(self, d, on_lines=False):
        """permutation of points (or lines) induced by diag(d0,d1,d2); lines transform by the inverse."""
        if on_lines: d = [self.INV[c] for c in d]
        M = self.MUL
        return np.array([self.pidx[self.norm((M[d[0], x], M[d[1], y], M[d[2], z]))] for (x, y, z) in self.pts])

    def generic_lines(self):
        """lines through none of (1:0:0),(0:1:0),(0:0:1): all three coordinates nonzero"""
        return np.array([i for i, (u, v, w) in enumerate(self.lines) if u and v and w])

    def loads(self, Sidx):
        x = np.zeros(self.N, dtype=np.int64); x[list(Sidx)] = 1
        return np.array([x[l].sum() for l in self.inc])
