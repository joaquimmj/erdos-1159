"""CP-SAT: is there a 3-fold blocking set of size <= K in PG(2,q)?  (decides D3 for the (1..4)-sets with D empty:
the Baer subplane and the Hermitian unital of PG(2,9)).  Usage: python3 m3_q9_sat.py q K timelimit"""
import sys, numpy as np
sys.path.insert(0, '.')
from plane import PG2
from ortools.sat.python import cp_model
q, K, tl = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
P = PG2(q); m = cp_model.CpModel(); x = [m.NewBoolVar('') for _ in range(P.N)]
for i in range(P.N): m.Add(sum(x[j] for j in np.where(P.inc[:, i])[0]) >= 3)   # lines (as points of the dual) through point i
m.Add(sum(x) <= K)
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = 1
st = sv.Solve(m); print(f"q={q} 3-fold line set of size <= {K}: {sv.StatusName(st)} ({sv.WallTime():.0f}s)")
