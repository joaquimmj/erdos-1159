"""Extremal sets for Theorem B: minimum |S_aff| with X = {(u,u^3)} <= S_aff, all affine lines of non-zero
slope blocked, optionally with the cap (every line of PG(2,p), restricted to S_aff, has <= 4 points).
Prints the residual R = S_aff - X and its largest collinear subset.
usage: python3 thmB_extremal.py p time_limit_s [cap4]
"""
import sys
from ortools.sat.python import cp_model
from cubics import plane


def main():
    p, tl = int(sys.argv[1]), float(sys.argv[2])
    cap = len(sys.argv) > 3
    pts, idx, lines = plane(p)
    X = {idx[(u, pow(u, 3, p), 1)] for u in range(p)}
    mdl = cp_model.CpModel()
    v = {i: mdl.NewBoolVar("x") for i, P in enumerate(pts) if i not in X and P[2] == 1}
    for L, l in zip(pts, lines):
        a, b, c = L
        free = [v[q] for q in l if q in v]
        i = len(X.intersection(l))
        if cap and free:
            mdl.Add(sum(free) <= 4 - i)
        if a != 0 and b != 0 and i == 0:
            mdl.AddBoolOr(free)
    mdl.Minimize(sum(v.values()))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = 2
    r = s.Solve(mdl)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(f"p={p} cap={cap} status={s.StatusName(r)}")
        return
    R = {i for i, x in v.items() if s.Value(x)}
    mx = max(len(R.intersection(l)) for l in lines)
    print(f"p={p} cap4={cap} status={s.StatusName(r)} |S_aff|={p + len(R)} (solver LB {p + s.BestObjectiveBound():.0f}) "
          f"|R|={len(R)} max collinear in R={mx} R={sorted(pts[i][:2] for i in R)}")


if __name__ == '__main__':
    main()
