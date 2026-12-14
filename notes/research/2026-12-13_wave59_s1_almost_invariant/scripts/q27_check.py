#!/usr/bin/env python3
"""Control at q = 27: is the H_{1,5}- (and H_{1,8}-) invariant cap-4 set a copy of the two-graph set?
Finds one cap-4 set invariant under H_{1,t} (t = 5, 8) with CP-SAT, prints its orbit decomposition
and line-load histogram, and compares with S2G = {y = x^3} u {y = -x^3} u {(0:0:1), (0:1:0)}
(tests: histogram, and whether the set is invariant under a conjugate of H_{1,3} found by brute force
over the torus normaliser is NOT attempted; instead we test the curve equations y^s = c x^t of its orbits)."""
import sys
import numpy as np
from ortools.sat.python import cp_model
sys.path.insert(0, '.')
from ff import Plane

q = 27
P = Plane(q)
G = P.g
def H_perm(s, t):
    return P.diag_perm((P.POW[s % 26], P.POW[t % 26], 1))
def orbits(pm):
    lab = -np.ones(P.N, dtype=np.int64); k = 0
    for i in range(P.N):
        if lab[i] < 0:
            j = i
            while lab[j] < 0: lab[j] = k; j = pm[j]
            k += 1
    return lab, k
for t in (3, 5, 8):
    lab, k = orbits(H_perm(1, t))
    m = cp_model.CpModel(); x = [m.NewBoolVar('') for _ in range(k)]
    for l in P.inc:
        cnt = np.bincount(lab[l], minlength=k); nz = np.nonzero(cnt)[0]
        e = sum(int(cnt[i]) * x[i] for i in nz); m.Add(e >= 1); m.Add(e <= 4)
    s = cp_model.CpSolver(); s.parameters.num_workers = 1; s.parameters.max_time_in_seconds = 30
    st = s.Solve(m)
    S = [i for i in range(P.N) if s.Value(x[lab[i]])]
    L = P.loads(S)
    tor = [P.pts[i] for i in S if P.pts[i][2] and P.pts[i][0] and P.pts[i][1]]
    # orbit curves: y^1 = c x^t  -> c = y / x^t
    cs = sorted(set(int(P.MUL[y, P.INV[P.POW[(P.LOG[x] * t) % 26]]]) for (x, y, z) in tor))
    print('t=%d %s |S|=%d torus=%d other=%s hist=%s  curve constants c (log_g): %s' % (
        t, s.StatusName(st), len(S), len(tor), [P.pts[i] for i in S if not (P.pts[i][2] and P.pts[i][0] and P.pts[i][1])],
        dict(enumerate(np.bincount(L))), [int(P.LOG[c]) for c in cs]))
