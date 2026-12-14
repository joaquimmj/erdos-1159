"""For each projective class of absolutely irreducible cubics over F_p (cubics.py), decide by CP-SAT whether
a (1..4)-set S of PG(2,p) contains the whole smooth rational locus X.  Solver verdicts (no certificate);
SAT models are re-verified line by line and stored.

usage: python3 sat_classes.py p time_limit_s workers [first_index last_index]
"""
import sys, json, time
from ortools.sat.python import cp_model
from cubics import classes, plane


def solve(p, pts, idx, lines, X, tl, workers):
    Xi = set(idx[P] for P in X)
    mdl = cp_model.CpModel()
    v = {i: mdl.NewBoolVar(f"x{i}") for i in range(len(pts)) if i not in Xi}
    for l in lines:
        i = sum(1 for q in l if q in Xi)
        free = [v[q] for q in l if q not in Xi]
        if i == 0:
            mdl.AddBoolOr(free)
        mdl.Add(sum(free) <= 4 - i)
    # redundant global cuts from the two incidence moments: (c-1)(c-4) <= 6p with c = |S| - 2p
    s = mdl.NewIntVar(0, len(pts), "s")
    mdl.Add(s == len(Xi) + sum(v.values()))
    lo = min(c for c in range(-p, 3 * p) if (c - 1) * (c - 4) <= 6 * p)
    hi = max(c for c in range(-p, 3 * p) if (c - 1) * (c - 4) <= 6 * p)
    mdl.Add(s >= 2 * p + lo)
    mdl.Add(s <= 2 * p + hi)
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = tl
    sol.parameters.num_workers = workers
    t = time.time()
    r = sol.Solve(mdl)
    dt = time.time() - t
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = sorted(Xi | {i for i, x in v.items() if sol.Value(x)})
        Sset = set(S)
        for l in lines:
            y = len(Sset.intersection(l))
            assert 1 <= y <= 4
        return 'SAT', dt, S
    return ('UNSAT' if r == cp_model.INFEASIBLE else 'UNKNOWN'), dt, None


def main():
    p, tl, workers = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    pts, idx, lines = plane(p)
    cl = classes(p)
    lo = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    hi = int(sys.argv[5]) if len(sys.argv) > 5 else len(cl)
    for k, (name, X) in enumerate(cl[lo:hi], start=lo):
        verdict, dt, S = solve(p, pts, idx, lines, X, tl, workers)
        rec = {'p': p, 'k': k, 'class': name, 'N': len(X), 'verdict': verdict, 'secs': round(dt, 1)}
        if S is not None:
            rec['S'] = [pts[i] for i in S]
            rec['X'] = [list(P) for P in X]
        print(json.dumps(rec), flush=True)


if __name__ == '__main__':
    main()
