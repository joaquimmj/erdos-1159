#!/usr/bin/env python3
"""Check of the pencil identity  E+(A) = (1/p) sum_{d} E_1(y_d) - |A|^4/p  for A in F_p^2, where d runs over the
p+1 directions and y_d(c) = |A cap {u_d . x = c}| is the affine load vector of the pencil through the ideal point d,
E_1(y) = sum_{c1+c2=c3+c4} y(c1)y(c2)y(c3)y(c4).  Also: the BF subgroup G = {(x, x^3)} in GF(27)^2 has E = |G|^3
and <= 3 points per line (Theorem D1 fails off prime fields).   usage: python3 energy_identity.py"""
import random
import numpy as np

def E_direct(A, p):
    f = np.zeros((p, p)); 
    for x, y in A: f[x, y] += 1
    return (np.abs(np.fft.fft2(f)) ** 4).sum() / p ** 2

def E1(y):
    p = len(y); return (np.abs(np.fft.fft(y)) ** 4).sum() / p

rng = random.Random(3)
for p in (13, 31, 101):
    A = set()
    while len(A) < 3 * p: A.add((rng.randrange(p), rng.randrange(p)))
    A = list(A)
    dirs = [(1, m) for m in range(p)] + [(0, 1)]
    tot = 0.0
    for u in dirs:
        y = np.zeros(p)
        for x, z in A: y[(u[0] * x + u[1] * z) % p] += 1
        tot += E1(y)
    rhs = tot / p - len(A) ** 4 / p
    print(f"p={p} |A|={len(A)}  E direct={E_direct(A, p):.1f}  pencil formula={rhs:.1f}")

import sys; sys.path.insert(0, '.')
from geom import Field
F = Field(3, 3)
G = [(x, F.pw(x, 3)) for x in range(27)]
Gs = set(G)
closed = all((int(F.add[a[0], b[0]]), int(F.add[a[1], b[1]])) in Gs for a in G for b in G)
# max points of G on an affine line y = m x + b or x = c
mx = 0
for m in range(27):
    for b in range(27):
        mx = max(mx, sum(1 for x, y in G if y == int(F.add[F.mul[m, x], b])))
print(f"GF(27): G = {{(x,x^3)}} additively closed: {closed}; max points of G on a non-vertical line: {mx}; E(G) = |G|^3 = {27**3}")
