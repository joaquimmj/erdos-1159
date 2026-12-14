"""Robustness of criticality: replace the row UB:L (load <= 4) of one off-pencil line L by load <= t.
usage: python3 relax5.py q shape t L1,L2,...   prints SAT/UNSAT per line (SAT models re-checked)."""
import sys, json, time
from inst import build
from mus import GroupSolver
q, shape, t, Ls = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), [int(x) for x in sys.argv[4].split(",")]
P, G = build(q, shape, sb=True)
for L in Ls:
    G2 = [g if g[0] != f"UB:{L}" else (g[0], g[1], "<=", t) for g in G]
    gs = GroupSolver(P.N, G2)
    t0 = time.time()
    ok, _ = gs.solve(list(range(len(G2))))
    r = {"q": q, "shape": shape, "line": L, "t": t, "sat": ok, "sec": round(time.time() - t0, 2)}
    if ok:
        S = set(v - 1 for v in gs.model(P.N))
        bad = [g[0] for g in G2 if (g[2] == ">=" and sum(p in S for p in g[1]) < g[3]) or (g[2] == "<=" and sum(p in S for p in g[1]) > g[3])]
        assert not bad
        r["load"] = sum(p in S for p in P.L[L]); r["S"] = sorted(S)
    print(json.dumps(r), flush=True)
