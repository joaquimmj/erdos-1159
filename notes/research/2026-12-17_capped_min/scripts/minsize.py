"""Least size of a blocking set of PG(2,p) with every line load in 1..C (CP-SAT, minimize).
Tests the wave-65 heuristic 'capped blocking sets have s >= 2p - c(C)'.
Usage: python3 -I minsize.py p C seconds"""
import sys
from ortools.sat.python import cp_model
p, C, sec = map(int, sys.argv[1:4])
pts = [(1, y, z) for y in range(p) for z in range(p)] + [(0, 1, z) for z in range(p)] + [(0, 0, 1)]
L = [[i for i, (x, y, z) in enumerate(pts) if (a * x + b * y + c * z) % p == 0] for (a, b, c) in pts]
m = cp_model.CpModel(); x = [m.NewBoolVar("") for _ in pts]
for ln in L:
    s = sum(x[i] for i in ln); m.Add(s >= 1); m.Add(s <= C)
m.Add(x[0] == 1)
m.Minimize(sum(x))
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = sec; sv.parameters.num_workers = 4
r = sv.Solve(m)
best = int(sv.ObjectiveValue()) if r in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None
print(f"p={p} C={C} status={sv.StatusName(r)} best={best} lower={int(sv.BestObjectiveBound())} 2p={2*p} 3(p+1)/2={3*(p+1)/2} time={sv.WallTime():.0f}s")
