"""Support-restricted / anchored SAT for (1..C)-sets in PG(2,q).

Variables: x_P for P in the support T (all points if T is not restricted).
Constraints: every line has 1 <= sum_{P in L cap T} x_P <= C; forced points x_P = 1.
Solver: Glucose 4 through pysat (CaDiCaL ignored the interrupt), wall-clock limit via interrupt.

Curve specs (affine graphs y = a x^k + b x + c, closure points not added):
   g:k:a:b:c        graph of a x^k + b x + c
   linf             all q+1 points of the line at infinity
   all              the whole plane
Anchors: same syntax after --anchor (points forced into S).
Usage: python3 sat_support.py q C timeout spec ... [--anchor spec ...]
"""
import sys
import time
import threading
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from plane import Plane


def curve_points(P, spec):
    q = P.q
    add, mul = P.add, P.mul
    if spec == "linf":
        return set(range(q * q, P.N))
    if spec == "all":
        return set(range(P.N))
    t, k, a, b, c = spec.split(":")
    assert t == "g"
    k, a, b, c = int(k), int(a), int(b), int(c)
    return {P.aff(x, add[add[mul[a, P.power(x, k)], mul[b, x]], c]) for x in range(q)}


def run(q, C, timeout, specs, anchors, P=None):
    P = P or Plane(q)
    T = set()
    for s in specs:
        T |= curve_points(P, s)
    F = set()
    for s in anchors:
        F |= curve_points(P, s)
    T |= F
    T = sorted(T)
    var = {pt: i + 1 for i, pt in enumerate(T)}
    top = len(T)
    clauses = []
    for li, row in enumerate(P.lines):
        lits = [var[pt] for pt in row if pt in var]
        if not lits:
            return "UNSAT-trivial(line missed by support)", None, len(T)
        clauses.append(lits)
        if len(lits) > C:
            enc = CardEnc.atmost(lits=lits, bound=C, top_id=top, encoding=EncType.seqcounter)
            top = max(top, enc.nv)
            clauses.extend(enc.clauses)
    for pt in F:
        clauses.append([var[pt]])
    s = Solver(name="glucose4", bootstrap_with=clauses)
    timer = threading.Timer(timeout, s.interrupt)
    timer.start()
    t0 = time.time()
    res = s.solve_limited(expect_interrupt=True)
    timer.cancel()
    model = s.get_model() if res else None
    s.delete()
    dt = time.time() - t0
    if res is None:
        return f"UNKNOWN({dt:.0f}s)", None, len(T)
    if not res:
        return f"UNSAT({dt:.1f}s)", None, len(T)
    S = [pt for pt in T if model[var[pt] - 1] > 0]
    ld = P.loads(S)
    assert ld.min() >= 1 and ld.max() <= C
    return f"SAT({dt:.1f}s)", S, len(T)


if __name__ == "__main__":
    args = sys.argv[1:]
    q, C, timeout = int(args[0]), int(args[1]), float(args[2])
    rest = args[3:]
    if "--anchor" in rest:
        i = rest.index("--anchor")
        specs, anchors = rest[:i], rest[i + 1:]
    else:
        specs, anchors = rest, []
    verdict, S, nT = run(q, C, timeout, specs, anchors)
    print(f"q={q} C={C} support={nT} specs={specs} anchors={anchors} -> {verdict}" + (f" |S|={len(S)}" if S else ""))
    if S:
        P = Plane(q)
        print("S =", [P.pts[i] for i in S])
