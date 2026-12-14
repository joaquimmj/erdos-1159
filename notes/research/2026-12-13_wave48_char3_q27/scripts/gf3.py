"""Finite fields F_{3^h} (and F_p for small primes) as integer tables.
Element a (0 <= a < q) encodes the polynomial sum_i d_i t^i, d_i = i-th base-p digit of a,
modulo a fixed irreducible polynomial found by search (lexicographically first monic one).
"""
import itertools
import numpy as np


def _digits(a, p, h):
    return [(a // p ** i) % p for i in range(h)]


def _enc(d, p):
    return sum((x % p) * p ** i for i, x in enumerate(d))


def _irreducible(p, h):
    # monic degree-h polynomial with no factor of degree <= h/2 (brute force over small q)
    if h == 1:
        return [0, 1]
    for tail in itertools.product(range(p), repeat=h):
        poly = list(tail) + [1]          # poly[i] = coeff of t^i
        if poly[0] == 0:
            continue
        ok = True
        for d in range(1, h // 2 + 1):
            for t2 in itertools.product(range(p), repeat=d):
                g = list(t2) + [1]
                # polynomial remainder poly mod g over F_p
                r = poly[:]
                for k in range(len(r) - 1, d - 1, -1):
                    c = r[k] % p
                    if c:
                        for j in range(d + 1):
                            r[k - d + j] = (r[k - d + j] - c * g[j]) % p
                if all(x % p == 0 for x in r[:d]):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return poly
    raise ValueError


class GF:
    def __init__(self, p, h=1):
        self.p, self.h, self.q = p, h, p ** h
        q = self.q
        self.mod = _irreducible(p, h)
        D = [_digits(a, p, h) for a in range(q)]
        self.D = np.array(D, dtype=np.int64)            # digit vectors
        add = np.zeros((q, q), dtype=np.int64)
        for a in range(q):
            for b in range(q):
                add[a, b] = _enc([x + y for x, y in zip(D[a], D[b])], p)
        mul = np.zeros((q, q), dtype=np.int64)
        for a in range(q):
            for b in range(q):
                prod = [0] * (2 * h - 1)
                for i, x in enumerate(D[a]):
                    if x:
                        for j, y in enumerate(D[b]):
                            prod[i + j] += x * y
                for k in range(2 * h - 2, h - 1, -1):
                    c = prod[k] % p
                    if c:
                        for j in range(h + 1):
                            prod[k - h + j] -= c * self.mod[j]
                mul[a, b] = _enc(prod[:h], p)
        self.add, self.mul = add, mul
        self.neg = np.array([int(np.where(add[a] == 0)[0][0]) for a in range(q)])
        self.sub = add[:, self.neg]                     # sub[a,b] = a - b
        self.inv = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.inv[a] = int(np.where(mul[a] == 1)[0][0])
        self.frob = np.array([self.pw(a, p) for a in range(q)])

    def pw(self, a, e):
        r = 1
        for _ in range(e):
            r = int(self.mul[r, a])
        return r

    def issquare(self, a):
        return a == 0 or self.pw(a, (self.q - 1) // 2) == 1
