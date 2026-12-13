"""(ii) W28-p6-type general line-free t-fold sets at p = 13 (CP-SAT small t-fold set, random padding that never
completes a full pencil, as in wave-28 relax13.py), sizes s = 23..31, target |U| = moment max and moment min.
For each U: rich points R = {P : P on >= r = ceil((s-1)/3) lines of U}; F exists iff R blocks every line and
|R| >= s and the minimum blocking subset of R has size <= s (then pad inside R).  Minimum by CP-SAT.
Usage: python3 check_ii.py p secs"""
import sys, random
from ortools.sat.python import cp_model
from common import PG, U_range
p = int(sys.argv[1]); secs = float(sys.argv[2])
G = PG(p); N = G.N; rnd = random.Random(13)
cache = {}
def small_tfold(t):
    if t in cache: return cache[t]
    m = cp_model.CpModel(); v = [m.NewBoolVar('') for _ in range(N)]
    for Q in range(N):
        c = sum(v[j] for j in G.ptlines[Q]); m.Add(c >= t); m.Add(c <= p)
    m.Minimize(sum(v)); sv = cp_model.CpSolver(); sv.parameters.num_workers = 1
    sv.parameters.max_time_in_seconds = secs; sv.Solve(m)
    cache[t] = [j for j in range(N) if sv.Value(v[j])]; return cache[t]
def pad(B, target):
    B = set(B); ld = [sum(1 for j in G.ptlines[Q] if j in B) for Q in range(N)]
    cand = [j for j in range(N) if j not in B]; rnd.shuffle(cand)
    for j in cand:
        if len(B) >= target: break
        if all(ld[Q] < p for Q in G.L[j]):
            B.add(j)
            for Q in G.L[j]: ld[Q] += 1
    return B, ld
def min_block(R):
    m = cp_model.CpModel(); f = {P: m.NewBoolVar('') for P in R}
    for j in range(N):
        m.Add(sum(f[P] for P in G.L[j] if P in f) >= 1)
    m.Minimize(sum(f.values())); sv = cp_model.CpSolver(); sv.parameters.num_workers = 1
    sv.parameters.max_time_in_seconds = secs; st = sv.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE): return sv.StatusName(st), int(sv.ObjectiveValue()), int(sv.BestObjectiveBound())
    return sv.StatusName(st), None, None
for s in range(2*p-3, 2*p+4):
    rr = U_range(p, s)
    if rr is None: continue
    Umin, Umax, t, Emin, Emax = rr; r = -(-(s-1)//3)
    for target in (Umin, Umax):
        for rep in range(1):
            B, ld = pad(small_tfold(t), target)
            ok = len(B) == target and min(ld) >= t and max(ld) <= p
            R = [P for P in range(N) if ld[P] >= r]
            blocks = all(any(P in set(R) for P in G.L[j]) for j in range(N))
            res = min_block(R) if blocks else ('R does not block', None, None)
            feas = blocks and res[1] is not None and res[1] <= s <= len(R)
            print(f"p={p} s={s} a={s-2*p:+d} t={t} r={r} |U|={len(B)} (target {target}, E={len(B)-t*(p+1)}) valid={ok} "
                  f"|R|={len(R)} min blocking subset of R: {res[1]} (bound {res[2]}, {res[0]}) -> F exists: {feas}", flush=True)
