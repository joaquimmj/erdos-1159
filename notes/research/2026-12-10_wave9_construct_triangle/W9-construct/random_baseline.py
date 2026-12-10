"""Random-model baseline for the torus family: replace f(v)=(1-v)v^{-r} by a uniformly random
map {2..p-1} -> Z_{p-1}; solve the generic-line problem with b<=C (vertex lines ignored,
which only makes the baseline easier).  For each p use k random draws (k = number of r-classes
in the torus scan) and report best cap.  usage: p k Cmax seed"""
import sys, random
from ortools.sat.python import cp_model

def solve(n, nu, C, tlim=30.0):
    md = cp_model.CpModel()
    x = [md.NewBoolVar(f'x{k}') for k in range(n)]
    md.Add(x[0] == 1)
    supp = [k for k in range(n) if nu[k]]
    for s in range(n):
        t = [nu[k]*x[(k - s) % n] for k in supp]
        md.Add(sum(t) >= 1); md.Add(sum(t) <= C)
    md.Add(sum(x) <= C)
    so = cp_model.CpSolver(); so.parameters.max_time_in_seconds = tlim; so.parameters.num_workers = 1
    r = so.Solve(md)
    return {cp_model.OPTIMAL: 'SAT', cp_model.FEASIBLE: 'SAT', cp_model.INFEASIBLE: 'UNSAT'}.get(r, 'UNKNOWN')

if __name__ == '__main__':
    p, k, Cmax, seed = map(int, sys.argv[1:5])
    rng = random.Random(seed); n = p-1; caps = []
    for _ in range(k):
        nu = [0]*n
        for v in range(p-2): nu[rng.randrange(n)] += 1
        cap = None
        for C in range(max(2, max(nu)), Cmax+1):
            st = solve(n, nu, C)
            if st == 'SAT': cap = C; break
        caps.append(cap)
    good = [c for c in caps if c is not None]
    print(p, 'k', k, 'best', min(good) if good else None, {c: caps.count(c) for c in set(caps)}, flush=True)
