#!/usr/bin/env python3
"""Perturbation test: Hamming distance from the best H-invariant set to the (1..C)-sets.

1. Orbit level: X = an H-invariant set minimising V_C (as in orbit_violation.py).
2. Point level: CP-SAT minimises |S symdiff X| over (1..C)-sets S (hint S = X), 1 worker.
Reports the counting lower bound V_C(X)/(q+1), the CP-SAT best distance found and its bound.
Usage: python3 point_repair.py q s t e C tl_orbit tl_point
"""
import sys
import numpy as np
from ortools.sat.python import cp_model
sys.path.insert(0, '.')
from ff import Plane

q, s, t, e, C = map(int, sys.argv[1:6]); tl1, tl2 = float(sys.argv[6]), float(sys.argv[7])
P = Plane(q); n = q - 1
perm = P.diag_perm((P.POW[(s * e) % n], P.POW[(t * e) % n], 1))
lab = -np.ones(P.N, dtype=np.int64); k = 0
for i in range(P.N):
    if lab[i] < 0:
        j = i
        while lab[j] < 0: lab[j] = k; j = perm[j]
        k += 1
m = cp_model.CpModel(); x = [m.NewBoolVar('') for _ in range(k)]; obj = []
for i in range(P.N):   # side points (not vertices) excluded, as in orbit_violation.py
    xx, yy, zz = P.pts[i]
    if not (xx and yy and zz) and (xx, yy, zz) not in ((0, 0, 1), (1, 0, 0), (0, 1, 0)):
        m.Add(x[lab[i]] == 0)
for l in P.inc:
    cnt = np.bincount(lab[l], minlength=k); nz = np.nonzero(cnt)[0]
    ld = sum(int(cnt[i]) * x[i] for i in nz)
    un = m.NewIntVar(0, 1, ''); ov = m.NewIntVar(0, q + 1, '')
    m.Add(ld + un >= 1); m.Add(ld - ov <= C); obj += [un, ov]
m.Minimize(sum(obj))
sv = cp_model.CpSolver(); sv.parameters.num_workers = 1; sv.parameters.max_time_in_seconds = tl1
st1 = sv.Solve(m)
X = np.array([sv.Value(x[lab[i]]) for i in range(P.N)])
V = int(sv.ObjectiveValue())
m2 = cp_model.CpModel(); y = [m2.NewBoolVar('') for _ in range(P.N)]
for l in P.inc:
    ld = sum(y[i] for i in l); m2.Add(ld >= 1); m2.Add(ld <= C)
m2.Minimize(sum((1 - y[i]) if X[i] else y[i] for i in range(P.N)))
for i in range(P.N): m2.AddHint(y[i], int(X[i]))
sv2 = cp_model.CpSolver(); sv2.parameters.num_workers = 1; sv2.parameters.max_time_in_seconds = tl2
st2 = sv2.Solve(m2)
d = sv2.ObjectiveValue() if st2 in (cp_model.OPTIMAL, cp_model.FEASIBLE) else float('nan')
print('q=%d H_{%d,%d}^(%d) C=%d orbit:%s V=%d |X|=%d  lower V/(q+1)=%.1f  point:%s d_best=%s bound=%.0f  d/q in [%.3f, %.3f]' % (
    q, s, t, e, C, sv.StatusName(st1), V, X.sum(), V / (q + 1), sv2.StatusName(st2), d, sv2.BestObjectiveBound(),
    max(V / (q + 1), sv2.BestObjectiveBound()) / q, d / q))
