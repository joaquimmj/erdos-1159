#!/usr/bin/env python3
"""Probe the least-degree curve through a stored witness: which lines it contains, how many points of S lie on
those lines, and D0 of S minus the points on contained lines.  Usage: python3 curve_probe.py file q"""
import sys, os, re, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ff import Plane, normalize
from linalg import D0, evalmat, kernel_vector, rank
fn, q = sys.argv[1], int(sys.argv[2]); P = Plane(q); F = P.F
S = sorted({P.idx[normalize(F, [int(t) % q for t in re.split(r'[ ,\t]+', l.split('#')[0].strip())[:3]])]
            for l in open(fn) if l.split('#')[0].strip()})
pts = P.P[np.asarray(S)]; d = D0(F, pts); E = evalmat(F, pts, d)
v = kernel_vector(F, E); Eall = evalmat(F, P.P, d)
val = np.zeros(P.N, dtype=np.int64)
for k in range(len(v)):
    if v[k]: val = F.add[val, F.mul[v[k], Eall[:, k]]]
Z = set(np.nonzero(val == 0)[0].tolist())
print('|S|', len(S), 'D0', d, 'zeros of the curve', len(Z), ' kernel dim', E.shape[1] - rank(F, E))
Sset = set(S); onlines = set(); cont = []
for j, u in enumerate(P.P):
    ln = np.nonzero(P.dotvec(u, P.P) == 0)[0]
    if all(int(i) in Z for i in ln):
        k = len(Sset.intersection(ln.tolist())); cont.append((tuple(map(int, u)), k)); onlines |= Sset.intersection(ln.tolist())
print('lines contained:', len(cont), cont[:20])
print('points of S on contained lines:', len(onlines))
rest = sorted(Sset - onlines)
if rest and len(rest) < len(S):
    print('D0(S minus those points) =', D0(F, P.P[np.asarray(rest)]), 'for', len(rest), 'points')
# points of S on triangle sides
side = [i for i in S if 0 in tuple(P.P[i])]
print('points of S with a zero coordinate:', len(side))
# support of the kernel forms (all basis vectors of the kernel at degree D0 of the remaining set)
from linalg import monomials
if rest:
    pr = P.P[np.asarray(rest)]; d2 = D0(F, pr); E2 = evalmat(F, pr, d2); v2 = kernel_vector(F, E2)
    mons = monomials(d2)
    print('degree', d2, 'form support (a,b,c):coef ->', [(mons[k], int(v2[k])) for k in range(len(v2)) if v2[k]])
