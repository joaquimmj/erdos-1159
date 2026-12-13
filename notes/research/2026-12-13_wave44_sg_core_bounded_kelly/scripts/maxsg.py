"""Step 3 (test of (B)): f_q(C) = max |T|, T in PG(2,q) non-collinear, no ordinary line, <= C points on
every line.  Normal form (valid over any field): T contains (1:0:0),(0:1:0),(0:0:1),(1:1:0),(1:0:1)
[triangle a,b,c in T; third T-points on ab and ac moved to (1:1:0),(1:0:1) by a diagonal map].
CP-SAT, 1 worker.  usage: maxsg.py q C timelimit [r]"""
import sys, json, os, time
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from pg2 import GF, all_points, dot, spectrum, norm


def incid(F):
    P = all_points(F)
    idx = {v: i for i, v in enumerate(P)}
    if F.r == 1:
        import numpy as np
        A = np.array(P); out = []
        for l in P:
            out.append(list(np.nonzero((A @ np.array(l)) % F.p == 0)[0]))
        return P, out
    return P, [[i for i, v in enumerate(P) if dot(F, l, v) == 0] for l in P]


PAIRS = False


def solve(F, C, tl, forbid=None):
    P, L = incid(F)
    md = cp_model.CpModel()
    x = [md.NewBoolVar("") for _ in P]
    for v in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1)]:
        md.Add(x[P.index(norm(F, v))] == 1)
    for l in L:
        s = sum(x[int(i)] for i in l)
        b = md.NewBoolVar("")
        md.Add(s <= 1).OnlyEnforceIf(b.Not())
        md.Add(s >= 3).OnlyEnforceIf(b)
        md.Add(s <= C)
        if PAIRS:  # redundant clauses: two chosen points on l force a third
            for a in range(len(l)):
                for c in range(a + 1, len(l)):
                    md.AddBoolOr([x[int(l[a])].Not(), x[int(l[c])].Not()] + [x[int(e)] for e in l if e != l[a] and e != l[c]])
    md.Maximize(sum(x))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = 1
    st = sv.Solve(md)
    T = [P[i] for i in range(len(P)) if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) and sv.Value(x[i])]
    return dict(q=F.q, C=C, status=sv.StatusName(st), value=len(T) if T else None,
                bound=int(sv.BestObjectiveBound()) if st != cp_model.INFEASIBLE else None,
                spec=spectrum(F, T) if T else {}, T=T, secs=round(sv.WallTime(), 1))


if __name__ == "__main__":
    q, C, tl = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    r = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    p = round(q ** (1 / r))
    F = GF(p, r)
    res = solve(F, C, tl)
    print(json.dumps({k: v for k, v in res.items() if k != "T"}), flush=True)
    od = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "maxsg")
    os.makedirs(od, exist_ok=True)
    json.dump(res, open(os.path.join(od, f"q{q}_C{C}.json"), "w"), default=str)
