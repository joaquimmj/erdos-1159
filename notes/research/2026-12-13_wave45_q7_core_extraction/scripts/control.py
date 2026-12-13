"""Encoding controls: the same CNF (with SB units) must be SAT where the shape is known to exist
(U3 at q = 4, 5, 9; U2 at q = 9).  SAT models are re-checked by plain line loads.
usage: python3 control.py q shape timeout_s"""
import sys, json, time, threading
from inst import build
from mus import GroupSolver
q, shape, tl = int(sys.argv[1]), sys.argv[2], float(sys.argv[3])
P, G = build(q, shape, sb=True)
gs = GroupSolver(P.N, G, name="glucose4")
timer = threading.Timer(tl, lambda: gs.s.interrupt()); timer.start()
t = time.time()
ok = gs.s.solve_limited(assumptions=gs.sel, expect_interrupt=True)
timer.cancel()
r = {"q": q, "shape": shape, "result": {True: "SAT", False: "UNSAT", None: "UNKNOWN"}[ok], "sec": round(time.time() - t, 1)}
if ok:
    S = set(v - 1 for v in gs.model(P.N))
    bad = [g[0] for g in G if (g[2] == ">=" and sum(p in S for p in g[1]) < g[3]) or (g[2] == "<=" and sum(p in S for p in g[1]) > g[3])]
    assert not bad, bad
    r["size"] = len(S); r["S"] = sorted(S)
print(json.dumps(r))
