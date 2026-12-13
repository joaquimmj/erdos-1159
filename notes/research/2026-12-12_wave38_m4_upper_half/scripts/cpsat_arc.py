"""CP-SAT for (k,4)-arcs in PG(2,q).
mode max : maximise |K| subject to every line load <= n (default n = 4).
mode t0  : for fixed size s, minimise #external lines subject to loads <= 4.
Optional symmetry breaking: none (to keep it simple and sound).
Usage: python3 cpsat_arc.py plane.txt max seconds [n]
       python3 cpsat_arc.py plane.txt t0 s seconds
Single worker. Prints bounds and the best set."""
import sys
from ortools.sat.python import cp_model

def read(fn):
    with open(fn) as fh:
        q, N = map(int, fh.readline().split())
        lines = [list(map(int, fh.readline().split())) for _ in range(N)]
    return q, N, lines

def main():
    fn, mode = sys.argv[1], sys.argv[2]
    q, N, lines = read(fn)
    m = cp_model.CpModel()
    X = [m.NewBoolVar(f"x{i}") for i in range(N)]
    if mode == 'max':
        secs = float(sys.argv[3]); n = int(sys.argv[4]) if len(sys.argv) > 4 else 4
        for L in lines:
            m.Add(sum(X[i] for i in L) <= n)
        m.Maximize(sum(X))
    else:
        s = int(sys.argv[3]); secs = float(sys.argv[4])
        E = []
        for L in lines:
            m.Add(sum(X[i] for i in L) <= 4)
            e = m.NewBoolVar("")
            m.Add(sum(X[i] for i in L) >= 1).OnlyEnforceIf(e.Not())
            E.append(e)
        m.Add(sum(X) == s)
        m.Minimize(sum(E))
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = secs
    sol.parameters.num_workers = 1
    st = sol.Solve(m)
    best = [i for i in range(N) if sol.Value(X[i])] if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else []
    print(f"q {q} mode {mode} status {sol.StatusName(st)} obj {sol.ObjectiveValue():.0f} bound {sol.BestObjectiveBound():.0f}")
    print("set", *best)

if __name__ == '__main__':
    main()
