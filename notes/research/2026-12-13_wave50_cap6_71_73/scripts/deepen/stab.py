#!/usr/bin/env python3
"""Exact stabiliser of a point set S in PG(2,p), p prime (wave-50 deepen, review edit 1).  Own code, standard library.
Step 1: for every point X of S, its profile = sorted tuple of the loads |L cap S| of the p+1 lines through X.  A
collineation fixing S preserves profiles.  If the fundamental triangle {e1,e2,e3} is a union of profile classes, every
element of Stab(S) permutes the triangle, hence is monomial (PGammaL(3,p) = PGL(3,p) for p prime).
Step 2: enumerate all 6 (p-1)^2 monomial maps  x_i -> a_i x_{pi(i)}  (a_3 = 1) and keep those with S^g = S.
usage: stab.py file p"""
import sys, itertools
from collections import Counter
fn, p = sys.argv[1], int(sys.argv[2])
def nrm(v):
    for x in v:
        if x % p: i = pow(x, p - 2, p); return tuple(y * i % p for y in v)
S = {nrm([int(t) for t in l.split()]) for l in open(fn) if l.strip() and not l.startswith('#')}
Sl = sorted(S)
# load of every line, via dual enumeration
lines = [(1, b, c) for b in range(p) for c in range(p)] + [(0, 1, c) for c in range(p)] + [(0, 0, 1)]
load = {L: sum(1 for X in Sl if (L[0] * X[0] + L[1] * X[1] + L[2] * X[2]) % p == 0) for L in lines}
prof = {X: tuple(sorted(load[L] for L in lines if (L[0] * X[0] + L[1] * X[1] + L[2] * X[2]) % p == 0)) for X in Sl}
cls = Counter(prof.values())
tri = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
print(f'|S|={len(S)} profile classes sizes={sorted(cls.values())}')
tri_union = all(X in S for X in tri) and set(X for X in Sl if prof[X] in {prof[T] for T in tri}) == set(tri)
print('triangle is a union of profile classes:', tri_union)
stab = []
for pi in itertools.permutations(range(3)):
    for a in range(1, p):
        for b in range(1, p):
            co = (a, b, 1)
            ok = True
            for X in Sl:
                Y = [0, 0, 0]
                for i in range(3): Y[pi[i]] = co[i] * X[i] % p
                if nrm(Y) not in S: ok = False; break
            if ok: stab.append((pi, a, b))
print(f'monomial maps preserving S: {len(stab)}')
for g in stab: print('  perm', g[0], 'diag', g[1], g[2], 1)
