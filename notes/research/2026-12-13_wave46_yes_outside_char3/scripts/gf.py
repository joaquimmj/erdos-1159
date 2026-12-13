"""Minimal GF(p^r) arithmetic tables.

Elements are integers 0..q-1 = coefficient vectors in base p (polynomial basis
modulo a monic irreducible polynomial of degree r found by brute force; the
polynomial is chosen primitive so that element `g` = x is a generator).
Usage: python3 gf.py q outfile   -> writes q, then add and mul tables (binary int32).
"""
import sys
import itertools
import numpy as np


def factor_q(q):
    for p in range(2, q + 1):
        if q % p == 0:
            r, t = 0, q
            while t % p == 0:
                t //= p
                r += 1
            assert t == 1, "q must be a prime power"
            return p, r


def polymulmod(a, b, mod, p):
    """a, b: coefficient lists (low degree first) of length r; mod monic of degree r."""
    r = len(mod) - 1
    res = [0] * (2 * r - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                res[i + j] = (res[i + j] + ai * bj) % p
    for d in range(2 * r - 2, r - 1, -1):
        c = res[d]
        if c:
            for k in range(r + 1):
                res[d - r + k] = (res[d - r + k] - c * mod[k]) % p
    return res[:r]


def tables(q):
    p, r = factor_q(q)
    if r == 1:
        a = np.arange(q)
        return p, r, (a[:, None] + a[None, :]) % q, (a[:, None] * a[None, :]) % q, None
    for tail in itertools.product(range(p), repeat=r):
        mod = list(tail) + [1]
        if mod[0] == 0:
            continue
        # test primitivity of x: order of x must be q-1
        x = [0] * r
        x[1 % r] = 1 if r > 1 else 0
        cur = [1] + [0] * (r - 1)
        order = None
        for k in range(1, q):
            cur = polymulmod(cur, x, mod, p)
            if cur == [1] + [0] * (r - 1):
                order = k
                break
        if order == q - 1:
            break
    def enc(v):
        return sum(c * p ** i for i, c in enumerate(v))
    def dec(n):
        return [(n // p ** i) % p for i in range(r)]
    add = np.zeros((q, q), dtype=np.int32)
    mul = np.zeros((q, q), dtype=np.int32)
    vecs = [dec(n) for n in range(q)]
    for i in range(q):
        for j in range(q):
            add[i, j] = enc([(a + b) % p for a, b in zip(vecs[i], vecs[j])])
    # multiplication via logs
    log = {}
    exp = []
    cur = [1] + [0] * (r - 1)
    xx = [0] * r
    xx[1] = 1
    for k in range(q - 1):
        exp.append(enc(cur))
        log[enc(cur)] = k
        cur = polymulmod(cur, xx, mod, p)
    for i in range(1, q):
        for j in range(1, q):
            mul[i, j] = exp[(log[i] + log[j]) % (q - 1)]
    return p, r, add, mul, mod


if __name__ == "__main__":
    q = int(sys.argv[1])
    p, r, add, mul, mod = tables(q)
    with open(sys.argv[2], "wb") as fh:
        np.array([q, p, r], dtype=np.int32).tofile(fh)
        add.astype(np.int32).tofile(fh)
        mul.astype(np.int32).tofile(fh)
    print("q", q, "p", p, "r", r, "modulus(low->high)", mod)
