"""Small finite fields GF(q), q = p or q = 3^r, with log/antilog tables.

Elements are integers 0..q-1.  For q = p: the residue.  For q = 3^r: base-3 digits = coefficients
of a polynomial modulo a fixed irreducible (x^2 + 2x + 2 for q = 9, x^3 + 2x + 1, i.e. x^3 = x + 2, for q = 27).
"""
import numpy as np

def prim_root(p):
    n = p - 1
    fs = [f for f in range(2, n + 1) if n % f == 0 and all(f % g for g in range(2, int(f ** .5) + 1))]
    for g in range(2, p):
        if all(pow(g, n // f, p) != 1 for f in fs):
            return g

class GF:
    def __init__(self, q):
        self.q = q
        if q in (9, 27):
            self.p, self.r = 3, {9: 2, 27: 3}[q]
            modpoly = {9: [2, 2, 1], 27: [1, 2, 0, 1]}[q]   # low -> high, monic
            r = self.r
            def to_vec(a):
                return [(a // 3 ** i) % 3 for i in range(r)]
            def to_int(v):
                return sum(c * 3 ** i for i, c in enumerate(v))
            add = np.zeros((q, q), int)
            for a in range(q):
                for b in range(q):
                    add[a, b] = to_int([(x + y) % 3 for x, y in zip(to_vec(a), to_vec(b))])
            def mulv(a, b):
                va, vb = to_vec(a), to_vec(b)
                prod = [0] * (2 * r - 1)
                for i, x in enumerate(va):
                    for j, y in enumerate(vb):
                        prod[i + j] = (prod[i + j] + x * y) % 3
                for d in range(2 * r - 2, r - 1, -1):
                    c = prod[d]
                    if c:
                        prod[d] = 0
                        for i in range(r):
                            prod[d - r + i] = (prod[d - r + i] - c * modpoly[i]) % 3
                return to_int(prod[:r])
            mul = np.array([[mulv(a, b) for b in range(q)] for a in range(q)])
            # primitive element
            for g in range(2, q):
                x, seen = 1, set()
                for _ in range(q - 1):
                    seen.add(x); x = mul[x, g]
                if len(seen) == q - 1:
                    break
            self.g = g
        else:
            self.p, self.r = q, 1
            a = np.arange(q)
            add = (a[:, None] + a[None, :]) % q
            mul = (a[:, None] * a[None, :]) % q
            self.g = prim_root(q)
        self.add, self.mul = add, mul
        self.neg = np.array([int(np.where(add[a] == 0)[0][0]) for a in range(q)])
        self.exp = np.zeros(q - 1, int)
        x = 1
        for i in range(q - 1):
            self.exp[i] = x; x = mul[x, self.g]
        self.log = np.full(q, -1, int)
        self.log[self.exp] = np.arange(q - 1)
        self.sub = add[:, self.neg]   # sub[a, b] = a - b

    def power(self, a, k):
        if a == 0:
            return 0
        return int(self.exp[(self.log[a] * k) % (self.q - 1)])

def generic_loads(F, pts):
    """pts: array (N,2) of affine torus points (x,y).  Returns (q-1)x(q-1) array of loads on
    generic lines y = alpha x + beta, alpha, beta != 0 (indexed alpha-1? no: by log)."""
    q = F.q
    X, Y = pts[:, 0], pts[:, 1]
    L = np.zeros((q, q), np.int64)
    for alpha in range(1, q):
        beta = F.sub[Y, F.mul[alpha, X]]
        L[alpha] += np.bincount(beta, minlength=q)
    return L[1:, 1:]

def moments(L, jmax=6):
    L = L.astype(float).ravel()
    out = []
    f = np.ones_like(L)
    for j in range(jmax):
        f = f * (L - j)
        out.append(f.mean())
    return out

def orbit(F, P, s, t, e):
    """H_{s,t}^{(e)}-orbit of torus point P = (x,y): {(x a^s, y a^t) : a in D_e}."""
    n = F.q - 1
    la = np.arange(0, n, e)       # logs of D_e
    lx, ly = F.log[P[0]], F.log[P[1]]
    return np.stack([F.exp[(lx + s * la) % n], F.exp[(ly + t * la) % n]], 1)

def orbit_id(F, P, s, t, e):
    """canonical label of the H-orbit of P: lexicographically least (log x, log y) in the orbit."""
    n = F.q - 1
    la = np.arange(0, n, e)
    lx = (F.log[P[0]] + s * la) % n
    ly = (F.log[P[1]] + t * la) % n
    k = lx * n + ly
    return int(k.min())
