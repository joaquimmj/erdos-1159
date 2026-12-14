"""CP-SAT search for exact collinear Steiner triple systems in PG(2,p):
point sets U with |U| = n and every line meeting U in 0, 1 or 3 points.
Independent test of the bound of sts_sign.md of the external notes
(research/alteration, bf806bc): for p = 3 mod 4 and n > (p-1)/2 one needs
n^2 - (3p+7)n + 3(p^2+p+1) <= 0.
Symmetry breaking: for n >= 7 an exact system contains four points, no three
collinear, so the standard frame is fixed in U.
Usage: python3 -B sts_sat.py p n [timelimit_seconds]
"""
import sys, time
from ortools.sat.python import cp_model

def run(p, n, tl):
    pts = [(x, y, 1) for x in range(p) for y in range(p)] + [(x, 1, 0) for x in range(p)] + [(1, 0, 0)]
    idx = {P: i for i, P in enumerate(pts)}
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{i}") for i in range(len(pts))]
    for L in pts:                      # lines have the same coordinate list
        on = [x[i] for i, P in enumerate(pts) if (L[0]*P[0]+L[1]*P[1]+L[2]*P[2]) % p == 0]
        assert len(on) == p+1
        b1 = m.NewBoolVar(""); b3 = m.NewBoolVar("")
        m.Add(b1+b3 <= 1)
        m.Add(sum(on) == b1+3*b3)
    m.Add(sum(x) == n)
    if n >= 7:
        for P in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]:
            m.Add(x[idx[P]] == 1)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = 4
    t = time.time()
    r = s.Solve(m)
    name = {cp_model.OPTIMAL: "SAT", cp_model.FEASIBLE: "SAT", cp_model.INFEASIBLE: "UNSAT"}.get(r, "TIMEOUT")
    d = (p-1)//2
    lhs = n*n-(3*p+7)*n+3*(p*p+p+1)
    pred = "-" if p % 4 != 3 else ("allowed" if (n <= d or lhs <= 0) else "excluded")
    sol = [pts[i] for i in range(len(pts)) if r in (cp_model.OPTIMAL, cp_model.FEASIBLE) and s.Value(x[i])]
    print(f"p={p} n={n} {name} time={time.time()-t:.1f}s  theorem(p=3 mod 4): {pred}  lhs(1)={lhs}" + (f"  U={sol}" if sol and n <= 21 else ""), flush=True)

if __name__ == "__main__":
    p, n = int(sys.argv[1]), int(sys.argv[2])
    run(p, n, float(sys.argv[3]) if len(sys.argv) > 3 else 120)
