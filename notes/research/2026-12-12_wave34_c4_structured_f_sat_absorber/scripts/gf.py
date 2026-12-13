"""Small finite-field arithmetic GF(p^r) with elements encoded as integers 0..q-1
(base-p digit vectors = coefficients of a polynomial modulo a fixed irreducible).
Tables: ADD, SUB, MUL (q x q numpy arrays), INV, plus helpers for planes."""
import itertools
import numpy as np


def _polymulmod(a, b, mod, p):
    # a, b: coefficient lists (low -> high), mod monic of degree r
    r = len(mod) - 1
    res = [0] * (2 * r - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                res[i + j] = (res[i + j] + ai * bj) % p
    for d in range(len(res) - 1, r - 1, -1):
        c = res[d]
        if c:
            for k in range(r + 1):
                res[d - r + k] = (res[d - r + k] - c * mod[k]) % p
    return res[:r]


def _is_primitive(mod, p, r):
    """mod irreducible and x primitive: order of x equals p^r - 1."""
    q = p ** r
    x = [0, 1] + [0] * (r - 2) if r > 1 else [0]
    if r == 1:
        return True
    cur = [1] + [0] * (r - 1)
    seen = 0
    for k in range(1, q):
        cur = _polymulmod(cur, x, mod, p)
        if cur == [1] + [0] * (r - 1):
            return k == q - 1
    return False


def find_modulus(p, r):
    if r == 1:
        return None
    for tail in itertools.product(range(p), repeat=r):
        mod = list(tail) + [1]
        if mod[0] == 0:
            continue
        if _is_primitive(mod, p, r):
            return mod
    raise ValueError


class GF:
    def __init__(self, p, r):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        digits = np.array([[(e // p ** i) % p for i in range(r)] for e in range(q)], dtype=np.int64)
        w = p ** np.arange(r)
        self.ADD = ((digits[:, None, :] + digits[None, :, :]) % p) @ w
        self.SUB = ((digits[:, None, :] - digits[None, :, :]) % p) @ w
        if r == 1:
            self.MUL = (np.arange(q)[:, None] * np.arange(q)[None, :]) % p
            g = next(g for g in range(2, p) if all(pow(g, (p - 1) // l, p) != 1 for l in _primefactors(p - 1))) if p > 2 else 1
            self.gen = g
        else:
            mod = find_modulus(p, r)
            # log tables: x is primitive
            exp = [0] * (q - 1)
            cur = [1] + [0] * (r - 1)
            for k in range(q - 1):
                exp[k] = int(np.dot(cur, w))
                cur = _polymulmod(cur, [0, 1] + [0] * (r - 2), mod, p)
            exp = np.array(exp)
            log = np.zeros(q, dtype=np.int64)
            log[exp] = np.arange(q - 1)
            M = np.zeros((q, q), dtype=np.int64)
            a = np.arange(1, q)
            M[1:, 1:] = exp[(log[a][:, None] + log[a][None, :]) % (q - 1)]
            self.MUL = M
            self.gen = int(exp[1])
        # exp/log for general use
        self.EXP = np.zeros(q - 1, dtype=np.int64)
        cur = 1
        for k in range(q - 1):
            self.EXP[k] = cur
            cur = int(self.MUL[cur, self.gen])
        self.LOG = np.full(q, -1, dtype=np.int64)
        self.LOG[self.EXP] = np.arange(q - 1)
        self.INV = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.INV[a] = self.EXP[(-self.LOG[a]) % (q - 1)]

    def pow(self, a, e):
        if a == 0:
            return 0 if e > 0 else 1
        return int(self.EXP[(self.LOG[a] * e) % (self.q - 1)])

    def powvec(self, e):
        """array v with v[x] = x^e."""
        v = np.zeros(self.q, dtype=np.int64)
        v[1:] = self.EXP[(self.LOG[1:] * e) % (self.q - 1)]
        if e == 0:
            v[0] = 1
        return v

    def trace(self, x, sub_e=None):
        """absolute trace to F_p (as integer of the prime subfield, encoded 0..p-1)."""
        t, y = 0, x
        for _ in range(self.r):
            t = int(self.ADD[t, y])
            y = self.pow(y, self.p)
        return t


def _primefactors(n):
    f, d = set(), 2
    while d * d <= n:
        while n % d == 0:
            f.add(d)
            n //= d
        d += 1
    if n > 1:
        f.add(n)
    return f


def loads(F, aff, inf_slopes=(), vertical_inf=False):
    """Line loads of S = affine points aff (list of (x,y)) + points at infinity
    (1:m:0) for m in inf_slopes and (0:1:0) if vertical_inf.
    Returns (L, V, Linf): L[m,b] load of y = m x + b, V[c] load of x = c, Linf."""
    q = F.q
    pts = np.array(sorted(set(map(tuple, aff))), dtype=np.int64).reshape(-1, 2)
    xs, ys = pts[:, 0], pts[:, 1]
    L = np.zeros((q, q), dtype=np.int64)
    for m in range(q):
        b = F.SUB[ys, F.MUL[m, xs]]
        L[m] += np.bincount(b, minlength=q)
    V = np.bincount(xs, minlength=q).astype(np.int64)
    inf_slopes = sorted(set(inf_slopes))
    for m in inf_slopes:
        L[m] += 1
    if vertical_inf:
        V += 1
    Linf = len(inf_slopes) + (1 if vertical_inf else 0)
    return L, V, Linf, len(pts) + Linf


def summary(F, aff, inf_slopes=(), vertical_inf=False):
    L, V, Linf, size = loads(F, aff, inf_slopes, vertical_inf)
    allv = np.concatenate([L.ravel(), V, [Linf]])
    hist = np.bincount(allv)
    return dict(size=size, min=int(allv.min()), max=int(allv.max()),
                hist={k: int(v) for k, v in enumerate(hist) if v})
