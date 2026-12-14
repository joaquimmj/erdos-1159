"""Generate (1..4)-sets of PG(2,p), p = 7, 11, at every size s of the moment window, with
random linear objectives (CP-SAT, 1 worker).  Output: out/gen_sets_p<p>.json  {s: [sets]}"""
import sys, json, random, os, time
from ortools.sat.python import cp_model
from pg import plane
p = int(sys.argv[1]); per = int(sys.argv[2]); tl = float(sys.argv[3])
PL = plane(p)
q = p
res = {}
lo = int(2*q + 2.5 - (24*q+9)**.5/2) - 1; hi = int(2*q + 2.5 + (24*q+9)**.5/2) + 1
srange = range(lo, hi + 1) if len(sys.argv) < 6 else range(int(sys.argv[4]), int(sys.argv[5]) + 1)
for s in srange:
    if 24*q + 9 - (2*s - 4*q - 5)**2 < 0:
        continue
    found = []
    for t in range(per):
        m = cp_model.CpModel()
        x = [m.NewBoolVar('x%d' % i) for i in range(PL.N)]
        for L in PL.lines:
            m.AddLinearConstraint(sum(x[i] for i in L), 1, 4)
        m.Add(sum(x) == s)
        # break the PGL symmetry only weakly: random objective
        rnd = random.Random(1000*s + t)
        m.Maximize(sum(rnd.randint(-5, 5) * x[i] for i in range(PL.N)))
        sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = 1
        sv.parameters.random_seed = t
        st = sv.Solve(m)
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            S = sorted(i for i in range(PL.N) if sv.Value(x[i]))
            if S not in found:
                found.append(S)
        elif st == cp_model.INFEASIBLE:
            break
    res[s] = found
    print(p, s, len(found), flush=True)
    os.makedirs("../out", exist_ok=True); json.dump(res, open("../out/gen_sets_p%d.json" % p, "w"))
os.makedirs('../out', exist_ok=True)
json.dump(res, open('../out/gen_sets_p%d.json' % p, 'w'))
