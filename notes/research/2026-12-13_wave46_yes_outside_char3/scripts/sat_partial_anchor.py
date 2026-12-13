"""Largest t such that some (1..C)-set S has |S cap G| >= t, G = graph(x^p) (an additive coset of order q).
Binary search with Glucose 4 (pysat); wall-clock limit per call.  Usage: python3 sat_partial_anchor.py q C timeout"""
import sys, time, threading
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from plane import Plane

def solve(P, C, G, t, timeout):
    var = {i: i + 1 for i in range(P.N)}; top = P.N; cl = []
    for row in P.lines:
        lits = [var[i] for i in row]; cl.append(lits)
        e = CardEnc.atmost(lits=lits, bound=C, top_id=top, encoding=EncType.seqcounter); top = max(top, e.nv); cl += e.clauses
    e = CardEnc.atleast(lits=[var[i] for i in G], bound=t, top_id=top, encoding=EncType.seqcounter); cl += e.clauses
    s = Solver(name="glucose4", bootstrap_with=cl); tm = threading.Timer(timeout, s.interrupt); tm.start()
    r = s.solve_limited(expect_interrupt=True); tm.cancel(); s.delete(); return r

q, C, timeout = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
P = Plane(q); p = P.p
G = [P.aff(x, P.power(x, p)) for x in range(q)]
lo, hi = 0, q  # lo feasible (assumed, not computed), hi infeasible (Prop B)
res = {}
for t in [q - 1, q - p, q - 2 * p, q // 2]:
    pass
while hi - lo > 1:
    t = (lo + hi) // 2
    t0 = time.time(); r = solve(P, C, G, t, timeout); res[t] = (r, round(time.time() - t0, 1))
    print(f"q={q} C={C} t={t} -> {r} ({res[t][1]}s)", flush=True)
    if r is True: lo = t
    elif r is False: hi = t
    else: break
print(f"RESULT q={q} C={C}: feasible t={lo}, infeasible/unknown from t={hi}")
