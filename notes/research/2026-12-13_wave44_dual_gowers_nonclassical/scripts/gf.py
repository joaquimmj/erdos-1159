"""Minimal GF(p^r) toolkit and PG(2,q) dual loads (self-contained).
Elements are ints 0..q-1 = base-p digit vectors (polynomial basis)."""
import itertools
import numpy as np


def _polymulmod(a, b, red, p, r):
    prod = [0] * (2 * r - 1)
    for i in range(r):
        if a[i]:
            for j in range(r):
                prod[i + j] += a[i] * b[j]
    for d in range(2 * r - 2, r - 1, -1):
        c = prod[d] % p
        prod[d] = 0
        if c:
            for k in range(r):
                prod[d - r + k] -= c * red[k]
    return [x % p for x in prod[:r]]


def _irreducible(p, r):
    """first monic irreducible x^r + sum red_k x^k (no roots / no factor test by brute force)."""
    if r == 1:
        return [0]
    for red in itertools.product(range(p), repeat=r):
        if red[0] == 0:
            continue
        # irreducible iff x^(p^r) = x mod f and gcd conditions; brute force: no nontrivial factor
        # of degree <= r//2: test by checking that the field built has a generator of order p^r-1
        q = p ** r
        x = [0] * r
        x[1 % r] = 1 if r > 1 else 0
        cur = [1] + [0] * (r - 1)
        seen = 0
        ok = True
        for e in range(1, q):
            cur = _polymulmod(cur, x, list(red), p, r)
            if cur == [1] + [0] * (r - 1):
                ok = (e == q - 1)
                break
        else:
            ok = False
        if ok:
            return list(red)   # primitive polynomial
    raise ValueError


class GF:
    def __init__(self, p, r=1):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        self.digs = np.array([[(a // p ** k) % p for k in range(r)] for a in range(q)], dtype=np.int64)
        w = p ** np.arange(r)
        self._w = w
        self._add = None
        self.neg = ((-self.digs) % p) @ w
        if r == 1:
            a = np.arange(q)
            self.mul = (a[:, None] * a[None, :]) % p
        else:
            red = _irreducible(p, r)
            # log tables from the primitive element x
            exp = np.zeros(q - 1, dtype=np.int64)
            cur = [1] + [0] * (r - 1)
            x = [0, 1] + [0] * (r - 2)
            for e in range(q - 1):
                exp[e] = sum(c * p ** k for k, c in enumerate(cur))
                cur = _polymulmod(cur, x, red, p, r)
            log = np.zeros(q, dtype=np.int64)
            log[exp] = np.arange(q - 1)
            A = np.arange(1, q)
            mul = np.zeros((q, q), dtype=np.int64)
            mul[1:, 1:] = exp[(log[A][:, None] + log[A][None, :]) % (q - 1)]
            self.mul = mul
            self.exp, self.log = exp, log
        self.inv = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.inv[a] = int(np.nonzero(self.mul[a] == 1)[0][0])
        tr = np.zeros(q, dtype=np.int64)
        for a in range(q):
            dsum, y = np.zeros(r, dtype=np.int64), a
            for _ in range(r):
                dsum = (dsum + self.digs[y]) % p
                y = self.pw(y, p)
            tr[a] = int(dsum @ w)
        assert tr.max() < p
        self.tr = tr

    @property
    def add(self):
        if self._add is None:   # q x q table, built on first use (avoid for q > 729)
            self._add = ((self.digs[:, None, :] + self.digs[None, :, :]) % self.p) @ self._w
        return self._add

    def addv(self, a, b):
        """vectorised addition without the table."""
        return ((self.digs[a] + self.digs[b]) % self.p) @ self._w

    def pw(self, x, e):
        if x == 0:
            return 0 if e > 0 else 1
        if self.r == 1:
            return pow(int(x), int(e), self.p)
        return int(self.exp[(self.log[x] * e) % (self.q - 1)])


def set_from_homog(F, triples):
    q = F.q
    A = np.zeros((q, q), dtype=bool)
    I = np.zeros(q + 1, dtype=bool)
    for a, b, c in triples:
        if F.r == 1:
            a, b, c = a % q, b % q, c % q
        if c != 0:
            ci = F.inv[c]
            A[F.mul[a, ci], F.mul[b, ci]] = True
        elif a != 0:
            I[F.mul[b, F.inv[a]]] = True
        else:
            I[q] = True
    return A, I


def loads(F, A, I):
    """(projective loads of all q^2+q+1 lines, affine-part loads cls[m,b] (m<q) and cls[q,c] vertical)."""
    q = F.q
    xs = np.arange(q)
    cls = np.zeros((q + 1, q), dtype=np.int64)
    for m in range(q):
        Y = F.add[F.mul[m, xs][:, None], xs[None, :]]
        cls[m] = A[xs[:, None], Y].sum(0)
    cls[q] = A.sum(1)
    proj = np.concatenate([(cls + I[:, None]).ravel(), [I.sum()]])
    return proj, cls


def read_triples(path):
    T = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        T.append(tuple(map(int, line.split()[:3])))
    return T


def twograph(F):
    """S = {(x, x^3)} u {(x, -x^3)} u {vertical point}; a (1..4)-set for q = 3^r, r odd."""
    q = F.q
    A = np.zeros((q, q), dtype=bool)
    for x in range(q):
        c = F.pw(x, 3)
        A[x, c] = True
        A[x, F.neg[c]] = True
    I = np.zeros(q + 1, dtype=bool)
    I[q] = True
    return A, I


def baer9(F):
    pts = set()
    for v in itertools.product(range(3), repeat=3):
        if v != (0, 0, 0):
            k = next(x for x in v if x)
            ki = F.inv[k]
            pts.add(tuple(int(F.mul[ki, x]) for x in v))
    return list(pts)


def unital9(F):
    pts = set()
    q = F.q
    for a, b, c in itertools.product(range(q), repeat=3):
        if (a, b, c) == (0, 0, 0):
            continue
        if F.add[F.add[F.pw(a, 4), F.pw(b, 4)], F.pw(c, 4)] == 0:
            k = next(x for x in (a, b, c) if x)
            ki = F.inv[k]
            pts.add(tuple(int(F.mul[ki, x]) for x in (a, b, c)))
    return list(pts)
