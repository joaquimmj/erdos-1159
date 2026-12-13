#!/usr/bin/env python3
"""Orbit structure and extra symmetry of the p = 71 witness (dg:7:1:3:cy = diagonal C_7 : C_3).
usage: describe71.py witnessfile"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', '..', 'compute', 'lsinv'))
import gfplane, families as FM
from collections import Counter
p = 71; F = gfplane.GF(p)
S = set()
for ln in open(sys.argv[1]):
    if ln.strip() and not ln.startswith('#'): S.add(F.norm(list(map(int, ln.split()))))
g = FM.gens_for(F, 'dg:7:1:3:cy')
print('generators', g)
print('invariant under its group:', all(F.apply(M, P) in S for M in g for P in S))
reps, rows, oid, pts = gfplane.build(F, g)
idx = {P: i for i, P in enumerate(pts)}
chosen = sorted({oid[idx[P]] for P in S})
print('|S| =', len(S), ' orbits used:', len(chosen), ' sizes:', sorted(Counter(reps[o][3] for o in chosen).items()))
print('small orbits used:', [reps[o] for o in chosen if reps[o][3] < 21])
# a few candidate extra symmetries: transpositions, inversion-type maps, Klein generators of the repo
try:
    import groups as G
    K = G.gens_for('klein', p)
    print('invariant under repo klein generators:', [all(F.apply(M, P) in S for P in S) for M in K])
except Exception as e:
    print('klein check skipped', e)
for name, M in [('x<->y', [[0, 1, 0], [1, 0, 0], [0, 0, 1]]), ('x<->z', [[0, 0, 1], [0, 1, 0], [1, 0, 0]]),
                ('y<->z', [[1, 0, 0], [0, 0, 1], [0, 1, 0]])]:
    print('invariant under', name, all(F.apply(M, P) in S for P in S))
# triangle sides x=0, y=0, z=0 and fundamental points
print('fundamental points in S:', [P for P in [(1, 0, 0), (0, 1, 0), (0, 0, 1)] if P in S])
for i, nm in enumerate('xyz'):
    print(f'|S on {nm}=0| =', sum(1 for P in S if P[i] == 0))
