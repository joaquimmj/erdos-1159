"""Exact CP-SAT test of Theorem A (memo section 2) at small primes.

Question: is there S with X = {(u,u^3)} <= S <= AG(2,p), |S| = p + 3*n4, such that for every slope m in a
chosen set M of class '-' slopes (3m a non-square) every line of slope m meets S in 1 (mod 3) points?
Theorem A: impossible when |M| > 3*j0/2, j0 = least even integer > a = n4 - (p-eps3)/6.
No cap on the loads is imposed (loads 1,4,7,...).  Solver verdicts (ortools CP-SAT), SAT models re-verified.
usage: python3 thmA_sat.py p [time_limit_s] [max_subsets]
"""
import sys, itertools, random
from ortools.sat.python import cp_model


def chi(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


def solve(p, M, n4, tl):
    X = {(u, pow(u, 3, p)) for u in range(p)}
    mdl = cp_model.CpModel()
    v = {}
    for a in range(p):
        for b in range(p):
            if (a, b) not in X:
                v[(a, b)] = mdl.NewBoolVar(f"x{a}_{b}")
    mdl.Add(sum(v.values()) == 3 * n4)
    for m in M:
        for c in range(p):
            pts = [(a, (m * a + c) % p) for a in range(p)]
            i = sum(1 for P in pts if P in X)
            t = mdl.NewIntVar(0, p, "t")
            mdl.Add(i + sum(v[P] for P in pts if P not in X) == 1 + 3 * t)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = 4
    r = s.Solve(mdl)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = set(X) | {P for P, x in v.items() if s.Value(x)}
        for m in M:
            for c in range(p):
                y = sum(1 for a in range(p) if (a, (m * a + c) % p) in S)
                assert y % 3 == 1
        return 'SAT'
    return 'UNSAT' if r == cp_model.INFEASIBLE else 'UNKNOWN'


def main():
    p = int(sys.argv[1])
    tl = float(sys.argv[2]) if len(sys.argv) > 2 else 60
    maxsub = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    eps3 = chi(-3, p)
    n = (p - eps3) // 6
    cls = [m for m in range(1, p) if chi(3 * m, p) == -1]
    random.seed(1)
    print(f"p={p} eps3={eps3} n={n} class- slopes={cls}")
    for a in range(0, 6):
        n4 = n + a
        j0 = a + 1 if (a + 1) % 2 == 0 else a + 2
        bound = 3 * j0 // 2
        for size in (bound, bound + 1):
            if size > len(cls) or size < 1:
                continue
            subs = list(itertools.combinations(cls, size))
            random.shuffle(subs)
            res = {}
            for M in subs[:maxsub]:
                r = solve(p, M, n4, tl)
                res[r] = res.get(r, 0) + 1
            print(f"  a={a} |S|={p + 3 * n4} j0={j0} bound={bound} |M|={size} "
                  f"({'allowed' if size <= bound else 'excluded by Thm A'}): {res}", flush=True)


if __name__ == '__main__':
    main()
