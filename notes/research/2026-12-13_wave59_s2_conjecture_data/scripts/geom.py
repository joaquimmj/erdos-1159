#!/usr/bin/env python3
"""Shared geometry for W59-S2-data: GF(q) tables, PG(2,q) points/lines, witness loaders.

Field convention for q = p^h, h > 1: elements are ints 0..q-1 (base-p digits = polynomial
coefficients) modulo the smallest monic primitive polynomial of degree h (lexicographic in the
coefficient tuple), which is the convention of the wave-25 plane builder, so the PG<q> witness files
(point indices of the spread model) can be decoded.  For q prime, elements are residues.
Points are normalised so that the first nonzero coordinate is 1.
"""
import itertools, os, re
import numpy as np


def _polymulmod(a, b, mod, p):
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


def _primitive_poly(p, h):
    q = p ** h
    for coeffs in itertools.product(range(p), repeat=h):
        mod = list(coeffs) + [1]
        if mod[0] == 0:
            continue
        cur = [1] + [0] * (h - 1)
        x = [0, 1] + [0] * (h - 2)
        order = None
        for e in range(1, q):
            cur = _polymulmod(cur, x, mod, p)
            if cur == [1] + [0] * (h - 1):
                order = e
                break
        if order == q - 1:
            return mod
    raise ValueError


def factor_q(q):
    for p in range(2, q + 1):
        if q % p == 0:
            h, r = 0, q
            while r % p == 0:
                r //= p; h += 1
            assert r == 1, "not a prime power"
            return p, h


class Field:
    def __init__(self, q):
        self.q = q
        p, h = factor_q(q)
        self.p, self.h = p, h
        if h == 1:
            self.add = (np.arange(q)[:, None] + np.arange(q)[None, :]) % q
            self.mul = (np.arange(q)[:, None] * np.arange(q)[None, :]) % q
            g = next(g for g in range(1, q) if q == 2 or len({pow(g, e, q) for e in range(q - 1)}) == q - 1)
            exp = [pow(g, e, q) for e in range(q - 1)]
        else:
            digits = [[(a // p ** k) % p for k in range(h)] for a in range(q)]
            enc = lambda d: sum(c * p ** k for k, c in enumerate(d))
            self.add = np.array([[enc([(x + y) % p for x, y in zip(digits[a], digits[b])]) for b in range(q)]
                                 for a in range(q)])
            mod = _primitive_poly(p, h)
            exp, cur = [], [1] + [0] * (h - 1)
            for e in range(q - 1):
                exp.append(enc(cur)); cur = _polymulmod(cur, [0, 1], mod, p)
            log = {v: e for e, v in enumerate(exp)}
            self.mul = np.zeros((q, q), dtype=np.int64)
            for a in range(1, q):
                for b in range(1, q):
                    self.mul[a, b] = exp[(log[a] + log[b]) % (q - 1)]
        self.exp = np.array(exp)
        self.log = np.full(q, -1); self.log[self.exp] = np.arange(q - 1)
        self.neg = np.array([int(np.where(self.add[a] == 0)[0][0]) for a in range(q)])
        self.inv = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.inv[a] = self.exp[(-self.log[a]) % (q - 1)]

    def normalize(self, v):
        v = [int(x) for x in v]
        for x in v:
            if x:
                i = int(self.inv[x])
                return tuple(int(self.mul[i, y]) for y in v)
        raise ValueError("zero vector")


def all_points(F):
    q = F.q
    pts = [(1, a, b) for a in range(q) for b in range(q)] + [(0, 1, b) for b in range(q)] + [(0, 0, 1)]
    return pts


def spread_index_to_hom(F, idx):
    """wave-25 Desarguesian spread model: affine (x, y) = x*q + y -> (x:y:1); ideal point q^2 + m
    (m < q) = direction (1, m) -> (1:m:0); q^2 + q -> (0:1:0)."""
    q = F.q
    if idx < q * q:
        return F.normalize((idx // q, idx % q, 1))
    m = idx - q * q
    return F.normalize((1, m, 0)) if m < q else (0, 1, 0)


def load_set(path):
    """Return (q, C or None, list of normalised points)."""
    txt = open(path).read().splitlines()
    head = [l for l in txt if l.startswith('#')]
    body = [l for l in txt if l.strip() and not l.startswith('#')]
    m = re.match(r"#\s*PG(\d+)\s+(\d+)", txt[0]) if txt else None
    if m:  # wave-25 index format
        q, C = int(m.group(1)), int(m.group(2))
        F = Field(q)
        idx = [int(t) for l in body for t in l.split()]
        return q, C, [spread_index_to_hom(F, i) for i in idx]
    rows = [[int(t) for t in l.split()] for l in body]
    assert all(len(r) >= 3 for r in rows), path
    q = None
    mm = re.search(r"PG\(2,\s*(\d+)\)", " ".join(head)) or re.search(r"[pq](\d+)_", os.path.basename(path)) \
        or re.search(r"PG2_(\d+)_", os.path.basename(path)) or re.search(r"p\s+(\d+)", " ".join(head))
    if mm:
        q = int(mm.group(1))
    if q is None:
        raise ValueError("cannot infer q for " + path)
    F = Field(q)
    pts = sorted(set(F.normalize([x % q for x in r[:3]]) for r in rows if len(r) == 3 or r[3] != 0))
    return q, None, pts


def lines_of(F):
    """Lines as normalised coordinate vectors; incidence via dot product."""
    return all_points(F)


def loads(F, S):
    q = F.q
    P = np.array(all_points(F))
    Sarr = np.array(S)
    # dot products mod field: use tables
    L = P  # lines have the same coordinates set
    d = F.add[F.add[F.mul[L[:, None, 0], Sarr[None, :, 0]], F.mul[L[:, None, 1], Sarr[None, :, 1]]],
              F.mul[L[:, None, 2], Sarr[None, :, 2]]]
    return (d == 0).sum(axis=1)


def write_cinput(F, S, path):
    """Plain-text input for the C programs: q, then add, mul, inv, log, exp tables, then n and S."""
    q = F.q
    with open(path, 'w') as f:
        f.write("%d\n" % q)
        for T in (F.add, F.mul):
            for row in T:
                f.write(" ".join(map(str, row)) + "\n")
        f.write(" ".join(map(str, F.inv)) + "\n")
        f.write(" ".join(map(str, F.log)) + "\n")
        f.write(" ".join(map(str, F.exp)) + "\n")
        f.write("%d\n" % len(S))
        for P in S:
            f.write("%d %d %d\n" % P)
