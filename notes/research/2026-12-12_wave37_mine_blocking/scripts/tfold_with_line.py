"""Sanity check (data): minimum size of a t-fold blocking set of PG(2,p) that CONTAINS a fixed line,
versus Ball's prime bound min((t+1/2)(p+1), (t+1)p).  CP-SAT, exact for small p.
Usage: python3 tfold_with_line.py p tmax [seconds]
"""
import sys
from ortools.sat.python import cp_model


def plane(p):
    pts = []
    for a in range(p):
        for b in range(p):
            pts.append((a, b, 1))
    for a in range(p):
        pts.append((a, 1, 0))
    pts.append((1, 0, 0))
    lines = [[i for i, P in enumerate(pts) if (L[0] * P[0] + L[1] * P[1] + L[2] * P[2]) % p == 0] for L in pts]
    return pts, lines


def main():
    p, tmax = int(sys.argv[1]), int(sys.argv[2])
    sec = float(sys.argv[3]) if len(sys.argv) > 3 else 60
    pts, lines = plane(p)
    for t in range(2, tmax + 1):
        m = cp_model.CpModel()
        x = [m.NewBoolVar("x%d" % i) for i in range(len(pts))]
        for L in lines:
            m.Add(sum(x[i] for i in L) >= t)
        for i in lines[0]:
            m.Add(x[i] == 1)
        m.Minimize(sum(x))
        s = cp_model.CpSolver()
        s.parameters.max_time_in_seconds = sec
        s.parameters.num_workers = 4
        r = s.Solve(m)
        bound = min((t + 0.5) * (p + 1), (t + 1) * p)
        print(p, t, s.StatusName(r), int(s.ObjectiveValue()), "lb", int(s.BestObjectiveBound()), "Ball", bound, flush=True)


if __name__ == "__main__":
    main()
