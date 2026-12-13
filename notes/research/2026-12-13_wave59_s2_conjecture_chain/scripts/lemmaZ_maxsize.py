"""Largest H_{s,t}-invariant set with ALL line loads <= a (CP-SAT maximisation, one worker).
Illustrates Lemma Z of the memo: for t >= a+1 such sets have o(p) points (Theorem B with j = a+1),
while for t <= a one whole orbit curve y^s = c x^t already gives p - 1 points.
Usage: python3 lemmaZ_maxsize.py a tlimit p1 p2 ... ; groups (1,3),(1,4),(1,5),(2,5), e in E (env-free: e list fixed below)."""
import sys
import numpy as np
from ortools.sat.python import cp_model
from ff import Field
from torus_orbits import TorusOrbits

a, tlimit = int(sys.argv[1]), float(sys.argv[2])
for p in map(int, sys.argv[3:]):
    F = Field(p)
    for (s, t, e) in [(1, 3, 1), (1, 3, 2), (1, 4, 2), (1, 4, 3), (1, 4, 5), (1, 4, 6), (1, 5, 2), (1, 5, 3), (1, 5, 6)]:
        if (p - 1) % e:
            continue
        T = TorusOrbits(F, s, t, e)
        rows, ngen = T.rows()
        osz = T.orbit_sizes()
        m = cp_model.CpModel()
        x = [m.NewBoolVar("") for _ in range(T.npo)]
        seen = set()
        for u, c in rows:
            key = (tuple(u), tuple(c))
            if key in seen:
                continue
            seen.add(key)
            m.Add(sum(int(ci) * x[int(ui)] for ui, ci in zip(u, c)) <= a)
        m.Maximize(sum(int(osz[i]) * x[i] for i in range(T.npo)))
        sv = cp_model.CpSolver()
        sv.parameters.num_workers = 1
        sv.parameters.max_time_in_seconds = tlimit
        st = sv.Solve(m)
        val = sv.ObjectiveValue()
        bnd = sv.BestObjectiveBound()
        tor = sum(int(osz[i]) * sv.Value(x[i]) for i in range(T.offX))
        print(f"a={a} p={p} (s,t,e)=({s},{t},{e}) status={sv.StatusName(st)} max|W|={int(val)} bound={int(bnd)} "
              f"torus_points={tor} torus_points/(p-1)={tor/(p-1):.3f}", flush=True)
