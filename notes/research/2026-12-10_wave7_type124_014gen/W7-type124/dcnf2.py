#!/usr/bin/env python3
"""dcnf.py + redundant local-profile constraints (implied for type-(1,2,4) sets of size s):
 point in S : (#2-secants, #4-secants) with a2 = s-1-3a4 ; point off S: b2 = s-p-1-3b4 (counts over all p+1 lines).
Usage: dcnf2.py p s "<item>" out.cnf"""
import sys, itertools
sys.path.insert(0, '.')
from gen124 import totalizer
from pysat.formula import IDPool
p = int(sys.argv[1]); s = int(sys.argv[2]); it = sys.argv[3]; out = sys.argv[4]
M, B, T, t = [f.split() for f in it.split(';')]
M = list(map(int, M)); B = list(map(int, B)); T = list(map(int, T)); t = int(t[0])
X = lambda mu, z: p*mu + (z % p) + 1
pool = IDPool(start_from=p*p+1)
cl = []
c = {}
for m in M: c[m] = 3
for m in B: c[m] = 1
for m in T: c[m] = 0
for mu in range(p):
    col = [X(mu, z) for z in range(p)]
    k = c[mu]
    for sub in itertools.combinations(col, k+1): cl.append([-v for v in sub])
    if k >= 1:
        for sub in itertools.combinations(col, p-k+1): cl.append(list(sub))
y4 = {}; y2 = {}
for a in range(p):
    for b in range(p):
        L = [X(mu, a*mu + b) for mu in range(p)]
        cl.append(L[:])
        for sub in itertools.combinations(L, 5): cl.append([-v for v in sub])
        for sub in itertools.combinations(range(p), 3):
            cl.append([-L[i] for i in sub] + [L[j] for j in range(p) if j not in sub])
        o = totalizer(L, pool, cl, 5)
        y4[(a, b)] = o[3]
        v = pool.id(); y2[(a, b)] = v   # v <-> o1 & ~o2
        cl += [[-v, o[1]], [-v, -o[2]], [v, -o[1], o[2]]]
mu0, mu1 = sorted(M)[:2]
for z in (0, 1, t): cl.append([X(mu0, z)])
cl.append([X(mu1, 0)])
# column types: 1+c = 4 (M), 2 (B), 1 (T)
for mu in range(p):
    for z in range(p):
        xv = X(mu, z)
        ls = [(a, (z - a*mu) % p) for a in range(p)]
        c4 = 1 if c[mu] == 3 else 0
        c2 = 1 if c[mu] == 1 else 0
        o4 = totalizer([y4[l] for l in ls], pool, cl, p+1)
        o2 = totalizer([y2[l] for l in ls], pool, cl, p+1)
        def eq(o, val):   # literal list meaning count == val (as conjunction); return clauses guard
            r = []
            if val > 0: r.append(o[val-1])
            if val < len(o): r.append(-o[val])
            return r
        for (guard, tot) in [(xv, s-1), (-xv, s-p-1)]:
            vals = [v for v in range(p+2) if tot - 3*v >= 0 and (p+1) - v - (tot - 3*v) >= 0]
            # aux per allowed value
            sel = []
            for v in vals:
                w2 = tot - 3*v
                v4, v2 = v - c4, w2 - c2
                if v4 < 0 or v2 < 0: continue
                sv = pool.id(); sel.append(sv)
                for lit in eq(o4, v4) + eq(o2, v2): cl.append([-sv, lit])
            cl.append([-guard] + sel)
with open(out, 'w') as f:
    f.write(f"p cnf {pool.top} {len(cl)}\n")
    for C in cl: f.write(' '.join(map(str, C)) + ' 0\n')
