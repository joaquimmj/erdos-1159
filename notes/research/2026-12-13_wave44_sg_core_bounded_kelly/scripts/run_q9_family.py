"""Step 4 (test of field-agnostic (A) where cap 4 exists): many (1..4)-sets of PG(2,9) (and a few of PG(2,27))
from CP-SAT with random objectives and a prescribed size window; report SGcore of each."""
import sys, os, json, random, collections
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from pg2 import GF, all_points, dot, line_loads
from sgcore import core
random.seed(11)


def find_set(F, C, size, tl, seed):
    P = all_points(F)
    L = [[i for i, v in enumerate(P) if dot(F, l, v) == 0] for l in P]
    md = cp_model.CpModel(); x = [md.NewBoolVar("") for _ in P]
    for l in L:
        s = sum(x[i] for i in l); md.Add(s >= 1); md.Add(s <= C)
    md.Add(sum(x) == size)
    rnd = random.Random(seed)
    md.Maximize(sum(rnd.randint(0, 9) * x[i] for i in range(len(P))))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = 1
    sv.parameters.random_seed = seed
    st = sv.Solve(md)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return [P[i] for i in range(len(P)) if sv.Value(x[i])]
    return None


rows = []
for (p, r, sizes, tl, reps) in [(3, 2, [16, 18, 20, 22, 24, 26, 28], 4.0, 5), (3, 3, [45, 54, 63, 72], 15.0, 1)]:
    F = GF(p, r)
    for s in sizes:
        for k in range(reps):
            S = find_set(F, 4, s, tl, 1000 * s + k)
            if S is None:
                rows.append(dict(q=F.q, size=s, core=None)); print(F.q, s, "no set found", flush=True); continue
            ll = line_loads(F, S); c = core(F, S, 20.0)
            rows.append(dict(q=F.q, size=s, lo=int(ll.min()), hi=int(ll.max()), core=c["value"], status=c["status"], spec=c["spec"]))
            print(rows[-1], flush=True)
json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "q9_q27_family.json"), "w"), indent=1, default=str)
for q in (9, 27):
    print(q, collections.Counter((r["size"], r["core"]) for r in rows if r["q"] == q))
