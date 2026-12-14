"""Exact minimum cap over ALL unions of cosets of a Singer subgroup (any number k of cosets).

Instance (q, m): m | N, H = subgroup of index m, T subset of Z_m nonempty, loads Lambda(j) = sum_{t in T} L(t-j).
min C with 1 <= Lambda <= C.  CP-SAT, one worker, translation symmetry broken by 0 in T.
Lower bounds reported: maxL (C >= max L) and BD (second moment + Bhatia-Davis, over all k).
Usage: python3 minC.py qlist mmax timelimit out.jsonl
"""
import sys, json, time
from fractions import Fraction as F
from ortools.sat.python import cp_model
from singer import singer_D, divisors, L_of, loads

def bd_lb(q, m):
    # least integer C such that some k in 1..m has V(k) <= (C - lam)(lam - 1), 1 <= lam <= C
    best = None
    for k in range(1, m + 1):
        lam = F(k * (q + 1), m)
        if lam < 1: continue
        V = F(q * k * (m - k), m * m)
        # need C >= lam and (C-lam)(lam-1) >= V
        if lam == 1:
            if V > 0: continue
            C = 1
        else:
            Cmin = lam + V / (lam - 1)
            C = -(-Cmin.numerator // Cmin.denominator)
        C = max(C, -(-lam.numerator // lam.denominator))
        best = C if best is None else min(best, C)
    return best

def solve(L, lb, tl):
    m = len(L)
    md = cp_model.CpModel()
    x = [md.NewBoolVar(f"x{c}") for c in range(m)]
    md.Add(x[0] == 1)
    Cv = md.NewIntVar(lb, sum(L), "C")
    sup = [c for c in range(m) if L[c]]
    for j in range(m):
        expr = sum(L[c] * x[(c + j) % m] for c in sup)  # t = c + j  => L(t - j) = L(c)
        md.Add(expr >= 1)
        md.Add(expr <= Cv)
    md.Minimize(Cv)
    s = cp_model.CpSolver()
    s.parameters.num_workers = 1
    s.parameters.max_time_in_seconds = tl
    st = s.Solve(md)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        T = [c for c in range(m) if s.Value(x[c])]
        return s.StatusName(st), int(s.Value(Cv)), int(s.BestObjectiveBound()), T
    return s.StatusName(st), None, int(s.BestObjectiveBound()), None

if __name__ == "__main__":
    qs = [int(a) for a in sys.argv[1].split(",")]
    mmax = sys.argv[2]
    tl = float(sys.argv[3]); out = open(sys.argv[4], "a")
    for q in qs:
        N, D = singer_D(q)
        lim = eval(mmax.replace("q", str(q)))
        for m in divisors(N):
            if m < 2 or m == N or m > lim: continue
            L = L_of(N, D, m)
            lb = max(max(L), bd_lb(q, m))
            t0 = time.time()
            st, C, bound, T = solve(L, lb, tl)
            rec = dict(q=q, N=N, m=m, d=N // m, maxL=max(L), bd=bd_lb(q, m), status=st, C=C,
                       bound=bound, k=(len(T) if T else None), T=T, sec=round(time.time() - t0, 2))
            if T:
                ld = loads(L, T); assert min(ld) >= 1 and max(ld) == C
            out.write(json.dumps(rec) + "\n"); out.flush()
            print(q, m, N // m, "maxL", max(L), "bd", rec["bd"], st, C, bound, rec["k"], rec["sec"], flush=True)
