"""CP-SAT test of Theorem A' (memo section 2.4) with one pencil of 'junk' at O = (0,0), pattern w = 2
(the shape of the characteristic-3 example S_A: every line through O is a 3-secant of S).

Question: is there S, X = {(u,u^3)} <= S <= AG(2,p), |S| = p + 3*n4 + 2, such that for every slope m in M
(class '-': 3m a non-square) the line y = m x meets S in 0 (mod 3) points (>= 3) and every other line of
slope m meets S in 1 (mod 3) points?   Theorem A': impossible if |M| > 3*j0/2, j0 = least even > a + 1,
a = n4 - (p - eps3)/6.
usage: python3 thmA2_sat.py p time_limit_s max_subsets
"""
import sys, itertools, random
from ortools.sat.python import cp_model


def chi(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


def solve(p, M, n4, tl):
    X = {(u, pow(u, 3, p)) for u in range(p)}
    mdl = cp_model.CpModel()
    v = {(a, b): mdl.NewBoolVar("x") for a in range(p) for b in range(p) if (a, b) not in X}
    mdl.Add(sum(v.values()) == 3 * n4 + 2)
    for m in M:
        for c in range(p):
            pts = [(a, (m * a + c) % p) for a in range(p)]
            i = sum(1 for P in pts if P in X)
            t = mdl.NewIntVar(0, p, "t")
            if c == 0:
                mdl.Add(i + sum(v[P] for P in pts if P not in X) == 3 + 3 * t)
            else:
                mdl.Add(i + sum(v[P] for P in pts if P not in X) == 1 + 3 * t)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = 2
    r = s.Solve(mdl)
    return {cp_model.OPTIMAL: 'SAT', cp_model.FEASIBLE: 'SAT', cp_model.INFEASIBLE: 'UNSAT'}.get(r, 'UNKNOWN')


def main():
    p, tl, maxsub = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    eps3 = chi(-3, p)
    n = (p - eps3) // 6
    cls = [m for m in range(1, p) if chi(3 * m, p) == -1]
    random.seed(3)
    print(f"p={p} eps3={eps3} n={n} class- slopes={cls}")
    for a in (-1, 0):
        n4 = n + a
        if n4 < 0:
            continue
        j0 = a + 2 if (a + 2) % 2 == 0 else a + 3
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
            print(f"  a={a} |S|={p + 3 * n4 + 2} j0={j0} bound={bound} |M|={size} "
                  f"({'allowed' if size <= bound else 'excluded by Thm A-prime'}): {res}", flush=True)


if __name__ == '__main__':
    main()
