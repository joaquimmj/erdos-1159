"""GF(p^r) via a primitive polynomial and exp/log tables. Elements are ints 0..q-1 whose base-p digits
are the coefficients (low -> high) of a polynomial modulo the chosen primitive polynomial."""
import itertools
import numpy as np


def _polymulmod(a, b, mod, p):
    r = len(mod)
    prod = [0] * (2 * r - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                prod[i + j] += ai * bj
    for d in range(2 * r - 2, r - 1, -1):  # x^r = -sum mod[k] x^k
        c = prod[d] % p
        prod[d] = 0
        for k in range(r):
            prod[d - r + k] -= c * mod[k]
    return [v % p for v in prod[:r]]


class GF:
    def __init__(self, p, r=1):
        self.p, self.r, self.q = p, r, p ** r
        q = self.q
        w = p ** np.arange(r)
        self.digs = np.array([[(a // p ** k) % p for k in range(r)] for a in range(q)], dtype=np.int64)
        self.add = np.empty((q, q), dtype=np.int64)
        for a in range(q):  # row by row (memory)
            self.add[a] = ((self.digs[a][None, :] + self.digs) % p) @ w
        self.neg = ((-self.digs) % p) @ w
        exp = np.zeros(q - 1, dtype=np.int64)
        if r == 1:
            g = next(g for g in range(2, p + 1) if g == p or len({pow(g, k, p) for k in range(p - 1)}) == p - 1) if p > 2 else 1
            for k in range(q - 1):
                exp[k] = pow(g, k, p)
        else:
            for mod in itertools.product(range(p), repeat=r):
                if mod[0] == 0:
                    continue
                x = [0, 1] + [0] * (r - 2)
                cur = [1] + [0] * (r - 1)
                seen = []
                ok = True
                for k in range(q - 1):
                    v = sum(c * p ** i for i, c in enumerate(cur))
                    if k > 0 and v == 1:
                        ok = False
                        break
                    seen.append(v)
                    cur = _polymulmod(cur, x, list(mod), p)
                if ok and len(set(seen)) == q - 1:
                    exp[:] = seen
                    self.modpoly = mod
                    break
        self.exp = exp
        self.log = np.zeros(q, dtype=np.int64)
        self.log[exp] = np.arange(q - 1)
        la = self.log
        self.mul = np.zeros((q, q), dtype=np.int64)
        self.mul[1:, 1:] = exp[(la[1:, None] + la[None, 1:]) % (q - 1)]
        self.inv = np.zeros(q, dtype=np.int64)
        self.inv[1:] = exp[(-la[1:]) % (q - 1)]
        tr = np.zeros(q, dtype=np.int64)  # absolute trace F_q -> F_p, as int 0..p-1
        for a in range(1, q):
            s = 0
            for i in range(r):
                s = self.add[s, exp[(la[a] * p ** i) % (q - 1)]]
            assert s < p
            tr[a] = s
        self.tr = tr
        self.half = self.inv[self.add[1, 1]] if p != 2 else None

    def pw(self, a, e):
        if a == 0:
            return 0 if e > 0 else 1
        return int(self.exp[(self.log[a] * e) % (self.q - 1)])
