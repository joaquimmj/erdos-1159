"""Small finite-field toolkit (F_q, q = p^r) with integer encoding and numpy tables.

Elements are integers 0..q-1 (base-p digits = coefficients of a polynomial in the
generator modulo a primitive polynomial).  0 is zero, 1 is one.
"""
import itertools
import numpy as np


def _polymulmod(a, b, mod, p):
    r = len(mod) - 1
    res = [0] * (2 * r)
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


class GF:
    def __init__(self, p, r=1):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        if r == 1:
            # primitive root
            for g in range(2, p):
                if all(pow(g, (p - 1) // f, p) != 1 for f in _prime_factors(p - 1)):
                    break
            if p == 2:
                g = 1
            self.exp = np.zeros(2 * (q - 1), dtype=np.int64)
            x = 1
            for k in range(2 * (q - 1)):
                self.exp[k] = x
                x = x * g % p
        else:
            # search a monic polynomial of degree r whose root has order q-1
            for tail in itertools.product(range(p), repeat=r):
                mod = list(tail) + [1]          # mod[k] = coeff of X^k, monic
                if mod[0] == 0:
                    continue
                elems = []
                cur = [1] + [0] * (r - 1)
                X = [0, 1] + [0] * (r - 2) if r >= 2 else [0]
                seen = set()
                ok = True
                for k in range(q - 1):
                    code = sum(c * p ** i for i, c in enumerate(cur))
                    if code in seen:
                        ok = False
                        break
                    seen.add(code)
                    elems.append(code)
                    cur = _polymulmod(cur, X, mod, p)
                if ok and len(seen) == q - 1:
                    self.mod = mod
                    break
            self.exp = np.array(elems + elems, dtype=np.int64)
        self.log = np.full(q, -1, dtype=np.int64)
        for k in range(q - 1):
            self.log[self.exp[k]] = k
        # tables
        digits = np.array([[(x // p ** i) % p for i in range(r)] for x in range(q)], dtype=np.int64)
        pw = np.array([p ** i for i in range(r)], dtype=np.int64)
        self.add = ((digits[:, None, :] + digits[None, :, :]) % p) @ pw
        self.neg = ((-digits) % p) @ pw
        self.mul = np.zeros((q, q), dtype=np.int64)
        nz = np.arange(1, q)
        self.mul[1:, 1:] = self.exp[(self.log[nz][:, None] + self.log[nz][None, :]) % (q - 1)]

    def power(self, x, k):
        if x == 0:
            return 0 if k > 0 else 1
        return int(self.exp[(self.log[x] * k) % (self.q - 1)])

    def g(self, k):
        return int(self.exp[k % (self.q - 1)])

    def nonzero(self):
        return range(1, self.q)


def _prime_factors(n):
    out, d = [], 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def projective_points(F):
    q = F.q
    pts = [(x, y, 1) for x in range(q) for y in range(q)]
    pts += [(x, 1, 0) for x in range(q)] + [(1, 0, 0)]
    return pts


def all_lines(F):
    # line [a,b,c]: a x + b y + c z = 0, same normalisation as points
    return projective_points(F)


def line_loads(F, S, lines=None, chunk=4000):
    """loads |l cap S| for every line (array aligned with `lines`)."""
    if lines is None:
        lines = all_lines(F)
    L = np.array(lines, dtype=np.int64)
    P = np.array(sorted(S), dtype=np.int64)
    out = np.zeros(len(L), dtype=np.int64)
    mul, add = F.mul, F.add
    for i in range(0, len(L), chunk):
        Lc = L[i:i + chunk]
        v = add[mul[Lc[:, 0][:, None], P[:, 0][None, :]], mul[Lc[:, 1][:, None], P[:, 1][None, :]]]
        v = add[v, mul[Lc[:, 2][:, None], P[:, 2][None, :]]]
        out[i:i + chunk] = (v == 0).sum(axis=1)
    return lines, out


def is_generic(line):
    a, b, c = line
    return a != 0 and b != 0 and c != 0
