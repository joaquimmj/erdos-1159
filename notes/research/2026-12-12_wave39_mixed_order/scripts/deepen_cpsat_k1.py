"""CP-SAT check of the branch k >= 1 (every Q notin S has e_Q >= r+3) for (1..4)-sets of size s in PG(2,q).
Same model as deepen_mkopb_k1.py; one point forced into S. Usage: q s seconds"""
import sys, plane
from ortools.sat.python import cp_model
q, s, sec = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
P = plane.PG2(q); N = P.N; T = s - q - 1; r = (-T) % 3; nmin = (T + r + 3)//3
m = cp_model.CpModel(); x = [m.NewBoolVar(f"x{i}") for i in range(N)]; z = [m.NewBoolVar(f"z{j}") for j in range(N)]
for j, L in enumerate(P.lines):
    sl = sum(x[i] for i in L); m.Add(sl >= 1); m.Add(sl <= 4); m.Add(sl + z[j] >= 2)
m.Add(sum(x) == s); m.Add(x[0] == 1)
for Q in range(N):
    m.Add(sum(z[j] for j in P.ptlines[Q]) <= q + 1 - nmin).OnlyEnforceIf(x[Q].Not())
sv = cp_model.CpSolver(); sv.parameters.num_workers = 1; sv.parameters.max_time_in_seconds = sec
st = sv.Solve(m)
print(f"q={q} s={s} u={s-2*q} r={r} nmin={nmin}: {sv.StatusName(st)} in {sv.WallTime():.1f}s, conflicts {sv.NumConflicts()}")
