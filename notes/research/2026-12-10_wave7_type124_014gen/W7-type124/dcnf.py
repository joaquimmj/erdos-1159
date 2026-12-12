#!/usr/bin/env python3
"""Direct CNF of one item (see items.py). Usage: dcnf.py p "<item line>" out.cnf
Variables X(mu,z) = p*mu + z + 1 for the affine point (1,mu,z); P0=(0,0,1), L0={x=0} tangent at P0.
Column mu (line y = mu x minus P0) holds c_mu = 3 (M), 1 (B), 0 (T) points.
Lines z = a*mu + b (all lines not through P0): count in {1,2,4}.  Units: (1,mu0,0),(1,mu0,1),(1,mu0,t),(1,mu1,0)."""
import sys, itertools
p = int(sys.argv[1]); it = sys.argv[2]; out = sys.argv[3]
M, B, T, t = [f.split() for f in it.split(';')]
M = list(map(int, M)); B = list(map(int, B)); T = list(map(int, T)); t = int(t[0])
X = lambda mu, z: p*mu + (z % p) + 1
cl = []
c = {}
for m in M: c[m] = 3
for m in B: c[m] = 1
for m in T: c[m] = 0
assert sorted(c) == list(range(p))
for mu in range(p):
    col = [X(mu, z) for z in range(p)]
    k = c[mu]
    for sub in itertools.combinations(col, k+1): cl.append([-v for v in sub])
    if k >= 1:
        for sub in itertools.combinations(col, p-k+1): cl.append(list(sub))
for a in range(p):
    for b in range(p):
        L = [X(mu, a*mu + b) for mu in range(p)]
        cl.append(L[:])
        for sub in itertools.combinations(L, 5): cl.append([-v for v in sub])
        for sub in itertools.combinations(range(p), 3):
            cl.append([-L[i] for i in sub] + [L[j] for j in range(p) if j not in sub])
mu0, mu1 = sorted(M)[:2]
for z in (0, 1, t): cl.append([X(mu0, z)])
cl.append([X(mu1, 0)])
with open(out, 'w') as f:
    f.write(f"p cnf {p*p} {len(cl)}\n")
    for C in cl: f.write(' '.join(map(str, C)) + ' 0\n')
