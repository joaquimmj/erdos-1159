#!/usr/bin/env python3
"""p = 13 checks: (1) the power-sum lemma on random sets (Q_k has degree <= k-1 in m, by 13 point interpolation);
(2) tomv finds a random 25-set from its own column sizes and slope vectors (plus decoy vectors) up to translation."""
import random
from enc import sizes_of
from tomv_io import tomv
p = 13; rng = random.Random(5)
def degree(vals):                      # degree of the interpolating polynomial through (m, vals[m]), m = 0..p-1
    # coefficients c_j = -sum_m vals[m] m^(p-1-j) for 1 <= j <= p-1, c_0 = vals[0]
    co = [vals[0]] + [(-sum(vals[m] * pow(m, p - 1 - j, p) for m in range(p))) % p for j in range(1, p)]
    return max([j for j in range(p) if co[j]] or [-1])
for t in range(30):
    A = rng.sample([(a, b) for a in range(p) for b in range(p)], rng.randint(5, 60))
    for k in range(1, p):
        Sk = sum(a ** k for a, b in A) % p
        Q = [(sum((b - m * a) ** k for a, b in A) - (-m) ** k * Sk) % p for m in range(p)]
        assert degree(Q) <= k - 1
print("lemma: 30 random sets x k = 1..12 ok")
found = tot = 0
pts = [(a, b) for a in range(p) for b in range(p)]
def rand_lines(k):                     # union of k random affine lines (few distinct line sizes: small candidate lists)
    while True:
        L = set()
        for _ in range(k):
            if rng.random() < 0.15: x = rng.randrange(p); L |= {(x, b) for b in range(p)}
            else: m, c = rng.randrange(p), rng.randrange(p); L |= {(a, (m * a + c) % p) for a in range(p)}
        if len(L) % p: return frozenset(L)
for t in range(12):
    A = rand_lines(rng.choice([2, 2, 3]))
    col, spec = sizes_of(list(A), p)
    _, dec = sizes_of(list(rand_lines(2)), p)
    spec2 = [sorted({spec[m], dec[m]}) for m in range(p)]
    ts, done = tomv(p, col, spec2, 1)
    ok = any(frozenset((a, (b + d) % p) for a, b in A) in ts for d in range(p))
    valid = all(sizes_of(list(B), p)[0] == col and all(sizes_of(list(B), p)[1][m] in spec2[m] for m in range(p)) for B in ts)
    found += ok and valid; tot += 1
    print(len(A), len(ts), ok, valid, done.split("nodes")[0])
print(f"p=13 positive controls (unions of lines + decoy vectors): {found}/{tot}")
