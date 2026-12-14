"""Section 6 of sts_sign.md (external notes, research/alteration, bf806bc):
cap 3, the only 2-secants are the three sides of the coordinate triangle.
Claim (p = 3 mod 4): the other points split by (chi(x), chi(y)) into four
classes of equal size m, each an exact collinear Steiner triple system.
The external script only tests m = 1 (n = 7).  Here CP-SAT looks for larger
examples (n = 4m+3) and, when one is found, the claim is tested on it.
For p = 1 mod 4 the same search is a control.
Usage: python3 -B triangle_sat.py p n [timelimit]"""
import sys, time
from collections import Counter
from itertools import combinations
from ortools.sat.python import cp_model

def chi(x, p):
    x %= p
    return 0 if x == 0 else (1 if pow(x, (p-1)//2, p) == 1 else -1)

def run(p, n, tl):
    pts = [(x, y, 1) for x in range(p) for y in range(p)] + [(x, 1, 0) for x in range(p)] + [(1, 0, 0)]
    idx = {P: i for i, P in enumerate(pts)}
    m = cp_model.CpModel()
    x = [m.NewBoolVar("") for _ in pts]
    E = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    sides = {(1, 0, 0), (0, 1, 0), (0, 0, 1)}
    for L in pts:
        on = [x[i] for i, P in enumerate(pts) if (L[0]*P[0]+L[1]*P[1]+L[2]*P[2]) % p == 0]
        if L in sides:
            m.Add(sum(on) == 2)
        else:
            b1 = m.NewBoolVar(""); b3 = m.NewBoolVar("")
            m.Add(b1+b3 <= 1)
            m.Add(sum(on) == b1+3*b3)
    for P in E:
        m.Add(x[idx[P]] == 1)
    m.Add(sum(x) == n)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = 4
    t = time.time()
    r = s.Solve(m)
    if r == cp_model.INFEASIBLE:
        print(f"p={p} n={n}: UNSAT ({time.time()-t:.1f}s)", flush=True); return
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(f"p={p} n={n}: TIMEOUT ({tl}s)", flush=True); return
    U = [pts[i] for i in range(len(pts)) if s.Value(x[i])]
    T = [P for P in U if P not in E]
    cls = Counter((chi(P[0], p), chi(P[1], p)) for P in T)
    # is every class closed (third point of two same-class points is in the class)?
    closed = True
    for A, B in combinations(T, 2):
        if (chi(A[0], p), chi(A[1], p)) != (chi(B[0], p), chi(B[1], p)):
            continue
        third = [C for C in U if C not in (A, B) and
                 (A[0]*(B[1]*C[2]-B[2]*C[1])-A[1]*(B[0]*C[2]-B[2]*C[0])+A[2]*(B[0]*C[1]-B[1]*C[0])) % p == 0]
        if len(third) != 1 or third[0] in E or (chi(third[0][0], p), chi(third[0][1], p)) != (chi(A[0], p), chi(A[1], p)):
            closed = False
    print(f"p={p} (mod 4: {p%4}) n={n}: SAT ({time.time()-t:.1f}s) class sizes={sorted(cls.values())} "
          f"four equal classes:{len(cls)==4 and len(set(cls.values()))==1} classes closed:{closed}  T={T}", flush=True)

if __name__ == "__main__":
    run(int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]) if len(sys.argv) > 3 else 120)
