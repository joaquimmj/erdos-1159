"""Minimum t-fold blocking sets without a full line in PG(2,q) (CP-SAT, 1 worker, time limit).
Compares with Ball's prime bound (t+1/2)(q+1).  Usage: python3 tfold.py q t1 t2 seconds"""
import sys
from ortools.sat.python import cp_model
from plane import pg2

def solve(q, t, secs):
    pts, lines, _ = pg2(q)
    N = len(pts)
    m = cp_model.CpModel()
    v = [m.NewBoolVar(f"v{i}") for i in range(N)]
    for L in lines:
        m.Add(sum(v[i] for i in L) >= t)
        m.Add(sum(v[i] for i in L) <= q)      # no full line
    m.Add(v[0] == 1)
    m.Minimize(sum(v))
    sv = cp_model.CpSolver(); sv.parameters.num_workers = 1; sv.parameters.max_time_in_seconds = secs
    st = sv.Solve(m)
    return sv.StatusName(st), int(sv.ObjectiveValue()), int(sv.BestObjectiveBound())

if __name__ == '__main__':
    q, ta, tb, secs = map(int, sys.argv[1:5])
    for t in range(ta, tb+1):
        st, ub, lb = solve(q, t, secs)
        print(f"q={q} t={t} status={st} best={ub} bound={lb} ball={(t+0.5)*(q+1)} t(q+1)={t*(q+1)} excess_best={ub-t*(q+1)}", flush=True)
