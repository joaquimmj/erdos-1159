"""Small finite-field toolkit for PG(2,q), q = p^r, elements encoded as integers 0..q-1.

Elements of GF(p^r) are polynomials over F_p in base-p digit encoding; multiplication uses
exp/log tables built from a primitive element.  Everything is numpy-vectorised.
"""
import numpy as np


def _is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def factor_prime_power(q):
    for p in range(2, q + 1):
        if q % p == 0:
            r, m = 0, q
            while m % p == 0:
                m //= p
                r += 1
            assert m == 1, "q must be a prime power"
            return p, r


class Field:
    def __init__(self, q):
        self.q = q
        self.p, self.r = factor_prime_power(q)
        p, r = self.p, self.r
        self.n = q - 1
        digits = np.array([[(x // p ** k) % p for k in range(r)] for x in range(q)], dtype=np.int64)
        w = p ** np.arange(r)
        # addition and negation tables
        self.add = ((digits[:, None, :] + digits[None, :, :]) % p) @ w
        self.neg = ((-digits) % p) @ w
        # find a primitive element: try monic irreducible moduli and generator x (or small ints if r = 1)
        if r == 1:
            for g in range(2, q + 1):
                g %= q
                if g == 0:
                    continue
                exp = [1]
                for _ in range(q - 2):
                    exp.append(exp[-1] * g % q)
                if len(set(exp)) == q - 1:
                    break
            self.exp = np.array(exp, dtype=np.int64)
        else:
            found = False
            for code in range(p ** r):
                low = [(code // p ** k) % p for k in range(r)]  # x^r = -(low poly)? use x^r = sum c_k x^k
                # multiplication by x in this basis: shift and reduce with x^r = sum low[k] x^k
                exp = [1]
                cur = [1] + [0] * (r - 1)
                ok = True
                for _ in range(q - 2):
                    top = cur[-1]
                    nxt = [0] + cur[:-1]
                    nxt = [(nxt[k] + top * low[k]) % p for k in range(r)]
                    cur = nxt
                    v = sum(cur[k] * p ** k for k in range(r))
                    if v == 1 or v == 0:
                        ok = False
                        break
                    exp.append(v)
                if ok and len(set(exp)) == q - 1:
                    found = True
                    break
            assert found
            self.exp = np.array(exp, dtype=np.int64)
        self.log = np.full(q, -1, dtype=np.int64)
        self.log[self.exp] = np.arange(q - 1)

    def mul(self, a, b):
        a = np.asarray(a)
        b = np.asarray(b)
        out = self.exp[(self.log[a] + self.log[b]) % self.n]
        return np.where((a == 0) | (b == 0), 0, out)

    def inv(self, a):
        a = np.asarray(a)
        return self.exp[(-self.log[a]) % self.n]

    def check(self):
        q = self.q
        a = np.arange(q)
        # distributivity spot check
        rng = np.random.default_rng(1)
        x, y, z = rng.integers(0, q, size=(3, 2000))
        lhs = self.mul(x, self.add[y, z])
        rhs = self.add[self.mul(x, y), self.mul(x, z)]
        assert np.all(lhs == rhs), "distributivity failed"
        assert np.all(self.add[a, self.neg[a]] == 0)
        return True


if __name__ == "__main__":
    for q in [5, 7, 9, 27, 31, 81, 243]:
        F = Field(q)
        F.check()
        print(q, "ok", F.p, F.r)
