"""Sharpness profile of Theorem B for partial slope sets M (memo section 3).
min |S_aff| over S_aff >= X = {(u,u^3)} in AG(2,p) meeting every line with slope in M (M = first k non-zero
slopes in a random order), against the bound  p + (p-eps3)/3 + 2*ceil(|M|/3) - 2.
usage: python3 thmB_partial.py p time_limit_s
"""
import sys, random
from ortools.sat.python import cp_model


def chi(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


def main():
    p, tl = int(sys.argv[1]), float(sys.argv[2])
    eps3 = chi(-3, p)
    X = {(u, pow(u, 3, p)) for u in range(p)}
    random.seed(7)
    order = list(range(1, p))
    random.shuffle(order)
    for k in range(1, p):
        M = order[:k]
        mdl = cp_model.CpModel()
        v = {(a, b): mdl.NewBoolVar("x") for a in range(p) for b in range(p) if (a, b) not in X}
        for m in M:
            for c in range(p):
                pts = [(a, (m * a + c) % p) for a in range(p)]
                if not any(P in X for P in pts):
                    mdl.AddBoolOr([v[P] for P in pts])
        mdl.Minimize(sum(v.values()))
        s = cp_model.CpSolver()
        s.parameters.max_time_in_seconds = tl
        s.parameters.num_workers = 2
        r = s.Solve(mdl)
        bound = p + (p - eps3) // 3 + 2 * (-(-k // 3)) - 2
        print(f"p={p} |M|={k} status={s.StatusName(r)} min|S_aff|={p + int(round(s.ObjectiveValue()))} "
              f"solver LB={p + s.BestObjectiveBound():.0f} TheoremB bound={bound}", flush=True)


if __name__ == '__main__':
    main()
