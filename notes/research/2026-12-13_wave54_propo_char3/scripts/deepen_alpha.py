"""Upper bound for the C = 6 transversal yield with the bijective centre (SSbij, T3, random g):
all D-points must be the E-points e_M; a line of base load 4 may not contain 3 of them.  The maximal yield
with free fallbacks is the independence number alpha(H) of the 3-uniform hypergraph H of over-cap lines.
Usage: nice -n 19 python3 deepen_alpha.py r G TL"""
import random
import sys
import time

import numpy as np
from ortools.sat.python import cp_model

from w54 import *
from deepen_cpsat import curves

rng = random.Random(31)
r, G, TL = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
F = GF(3, r)
q = F.q
P0, T, nu = SA_family(F, 1)
P = PlaneQ(F)
CO = all_coords(P)
Tidx = P.index(P.normv(np.array(T, dtype=np.int64)))
L = loads_idx(P, Tidx, CO)
kk = {int(t): int(np.sum(L[P.lines_through(tuple(CO[t]))] == 1)) for t in Tidx}
t = max(kk, key=lambda s: kk[s])
tans = tangent_lines(P, L, CO, t)
sec = [int(next(x for x in P.lines_through(tuple(CO[M])) if x != t)) for M in tans]
name, a2, a4, a6 = curves(F)[0]
E = weierstrass_points(P, CO, a2, a4, a6)
Es = set(int(e) for e in E)
O = int(P.index(P.normv(np.array([(0, 1, 0)])))[0])
Ofix = set(int(l) for l in P.lines_through(tuple(CO[O])))
for gi in range(G):
    t0 = time.time()
    g = random_map(F, rng, tuple(int(c) for c in CO[t]), tuple(int(c) for c in CO[O]))
    gT = apply_idx(P, CO, g, Tidx)
    gTs = set(int(x) for x in gT) - {O}
    B = loads_idx(P, np.array(sorted(gTs)), CO)
    img = apply_idx(P, CO, g, sec)
    J = cross_index(P, np.repeat(CO[O][None, :], len(img), axis=0), CO[img])
    D = []
    for j in J:
        D.append(next(int(x) for x in P.lines_through(tuple(CO[int(j)])) if int(x) in Es))
    online = {}
    for i, d in enumerate(D):
        for l in P.lines_through(tuple(CO[d])):
            l = int(l)
            if l not in Ofix:
                online.setdefault(l, []).append(i)
    edges = [v for l, v in online.items() if int(B[l]) + len(v) > 6]
    assert all(len(v) == 3 and int(B[l]) == 4 for l, v in online.items() if int(B[l]) + len(v) > 6)
    m = cp_model.CpModel()
    x = [m.NewBoolVar('') for _ in D]
    for e in edges:
        m.Add(sum(x[i] for i in e) <= 2)
    m.Maximize(sum(x))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = TL
    s.parameters.num_search_workers = 1
    st = s.Solve(m)
    print('q=%d k=%d |H|=%d (random model q^2/486 = %.0f) alpha(H) = %d (bound %d, %s) = %.3fq  [%.0fs]' % (
        q, len(D), len(edges), q * q / 486, s.ObjectiveValue(), s.BestObjectiveBound(), s.StatusName(st),
        s.ObjectiveValue() / q, time.time() - t0))
    sys.stdout.flush()
