"""Sampled criticality at another order: for each listed group g, is (all \\ {g}) SAT?  (per-solve cap)
usage: python3 nec_sample.py q shape cap_s label1,label2,...   ('rand:k' = k random off-pencil rows, seed 1)"""
import sys, json, time, threading, random
from inst import build
from mus import GroupSolver
q, shape, cap, arg = int(sys.argv[1]), sys.argv[2], float(sys.argv[3]), sys.argv[4]
P, G = build(q, shape, sb=True)
gs = GroupSolver(P.N, G, name="glucose4")
lab = [g[0] for g in G]
if arg.startswith("rand"):
    S0 = {P.point(v) for v in [(0, 0, 1), (0, 1, 1), (1, 0, 1)]}
    cand = [l for i, l in enumerate(lab) if l[:2] in ("LB", "UB") and not (l[:2] == "LB" and S0 & set(G[i][1]))]
    if arg.startswith("randLB:"):
        cand = [l for l in cand if l[:2] == "LB"]
    picks = random.Random(1).sample(cand, int(arg.split(":")[1]))
else:
    picks = arg.split(",")
for l in picks:
    i = lab.index(l)
    timer = threading.Timer(cap, lambda: gs.s.interrupt()); timer.start()
    t = time.time()
    ok = gs.s.solve_limited(assumptions=[gs.sel[j] for j in range(len(G)) if j != i], expect_interrupt=True)
    timer.cancel(); gs.s.clear_interrupt()
    r = {"q": q, "shape": shape, "drop": l, "result": {True: "SAT", False: "UNSAT", None: "UNKNOWN"}[ok], "sec": round(time.time() - t, 1)}
    if ok:
        S = set(v - 1 for v in gs.model(P.N))
        bad = [g[0] for g in G if (g[2] == ">=" and sum(p in S for p in g[1]) < g[3]) or (g[2] == "<=" and sum(p in S for p in g[1]) > g[3])]
        assert bad == [l], bad
        r["load"] = sum(p in S for p in G[i][1])
    print(json.dumps(r), flush=True)
