"""Finite field GF(p^h) by tables. Elements are ints 0..q-1 (base-p digits = coefficients of the polynomial
basis). The modulus is the first monic polynomial of degree h, in itertools.product order of its low
coefficients, whose root is primitive. This is the same convention as the plane builder used for the
wave-25 witness files, so witness coordinates read directly."""
import itertools
import numpy as np


def _pmm(a, b, mod, p):
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                res[i + j] = (res[i + j] + x * y) % p
    n = len(mod) - 1
    for d in range(len(res) - 1, n - 1, -1):
        c = res[d]
        if c:
            for k in range(n + 1):
                res[d - n + k] = (res[d - n + k] - c * mod[k]) % p
    return (res + [0] * n)[:n]


def primitive_modulus(p, h):
    for co in itertools.product(range(p), repeat=h):
        mod = list(co) + [1]
        if mod[0] == 0:
            continue
        one = [1] + [0] * (h - 1)
        cur, order = one, None
        for e in range(1, p ** h):
            cur = _pmm(cur, [0, 1], mod, p)
            if cur == one:
                order = e
                break
        if order == p ** h - 1:
            return mod
    raise ValueError


class GF:
    def __init__(self, p, h=1, modulus=None):
        self.p, self.h, self.q = p, h, p ** h
        q = self.q
        dig = np.array([[(a // p ** k) % p for k in range(h)] for a in range(q)], dtype=np.int64)
        w = np.array([p ** k for k in range(h)], dtype=np.int64)
        self.dig = dig
        self.add = ((dig[:, None, :] + dig[None, :, :]) % p) @ w
        self.neg = ((-dig) % p) @ w
        if h == 1:
            g = next(g for g in range(2, p) if len({pow(g, e, p) for e in range(p - 1)}) == p - 1) if p > 2 else 1
            powers = [pow(g, e, p) for e in range(q - 1)]
        else:
            mod = modulus if modulus is not None else primitive_modulus(p, h)
            powers, cur = [], [1] + [0] * (h - 1)
            for e in range(q - 1):
                powers.append(int(np.dot(cur, w)))
                cur = _pmm(cur, [0, 1], mod, p)
        assert len(set(powers)) == q - 1
        self.exp = np.array(powers, dtype=np.int64)
        self.log = np.zeros(q, dtype=np.int64)
        self.log[self.exp] = np.arange(q - 1)
        self.mul = np.zeros((q, q), dtype=np.int64)
        for a in range(1, q):
            self.mul[a, 1:] = self.exp[(self.log[a] + self.log[1:]) % (q - 1)]
        self.inv = np.zeros(q, dtype=np.int64)
        self.inv[1:] = self.exp[(-self.log[1:]) % (q - 1)]
        if h == 1:  # sanity: tables agree with integer arithmetic mod p
            a = np.arange(q)
            assert (self.add == (a[:, None] + a[None, :]) % p).all()
            assert (self.mul == (a[:, None] * a[None, :]) % p).all()

    def pw(self, a, e):
        if e == 0:
            return 1
        if a == 0:
            return 0
        return int(self.exp[(int(self.log[a]) * e) % (self.q - 1)])

    def sub(self, a, b):
        return int(self.add[a, self.neg[b]])
