"""Exact CP-SAT minimum of |S| over sets S of PG(2,p) (or AG) with X = {(u,u^3)} <= S that meet every line
(mode 'pg'), or every affine line of non-zero slope (mode 'ag', S affine).  No cap on the loads.
Theorem B (memo section 3):  |S_aff| >= p + (p-eps3)/3 + 2*ceil(|M|/3) - 2  when S_aff blocks the affine
lines with slope in M (M a set of non-zero slopes); Corollary B: |S| >= 2p - 2 in PG(2,p).
usage: python3 thmB_min.py p mode time_limit_s
"""
import sys
from ortools.sat.python import cp_model
from cubics import plane


def chi(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


def main():
    p, mode, tl = int(sys.argv[1]), sys.argv[2], float(sys.argv[3])
    pts, idx, lines = plane(p)
    X = {idx[(u, pow(u, 3, p), 1)] for u in range(p)}
    mdl = cp_model.CpModel()
    v = {}
    for i, P in enumerate(pts):
        if i in X:
            continue
        if mode == 'ag' and P[2] == 0:
            continue
        v[i] = mdl.NewBoolVar(f"x{i}")
    nl = 0
    for L, l in zip(pts, lines):
        # line a X + b Y + c Z = 0 with L = (a,b,c); slope m = -a/b; affine iff (a,b) != (0,0)
        a, b, c = L
        if mode == 'ag':
            if b == 0 or a == 0:      # vertical, horizontal or the line at infinity
                continue
        if X.intersection(l):
            continue
        mdl.AddBoolOr([v[q] for q in l if q in v])
        nl += 1
    mdl.Minimize(sum(v.values()))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = 4
    r = s.Solve(mdl)
    eps3 = chi(-3, p)
    M = p - 1
    pred = p + (p - eps3) // 3 + 2 * (-(-M // 3)) - 2
    print(f"p={p} mode={mode} lines to block={nl} status={s.StatusName(r)} min|S|={p + int(round(s.ObjectiveValue()))} "
          f"lower bound proved by solver={p + s.BestObjectiveBound():.1f}  Theorem B (ag, all non-zero slopes): |S_aff| >= {pred}; Corollary B (pg): |S| >= {2*p-2}")


if __name__ == '__main__':
    main()
