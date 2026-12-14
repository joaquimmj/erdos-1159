"""c(PH(2,R)) <= C ? by SAT (CaDiCaL via pysat, cardinality by sequential counters).
Symmetry break: by transitivity of PGL(3,R) on points, one fixed point (0:0:1) is in T.
usage: python3 ph_sat.py p C seconds"""
import sys, time, threading, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ph import build
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver
p, C, tl = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
for kind in ("Z", "eps"):
    t = time.time()
    P, inc = build(p, kind)
    pool = IDPool(start_from=len(P) + 1)
    cls = []
    for x in inc:
        lits = [i + 1 for i in x]
        cls.append(lits)  # >= 1
        cls += CardEnc.atmost(lits, bound=C, vpool=pool, encoding=EncType.seqcounter).clauses
    cls.append([P.index((0, 0, 1)) + 1])
    s = Solver(name="cadical153", bootstrap_with=cls)
    timer = threading.Timer(tl, lambda: s.interrupt()); timer.start()
    r = s.solve_limited(expect_interrupt=True)
    timer.cancel()
    res = {True: "SAT", False: "UNSAT", None: "TIMEOUT"}[r]
    extra = ""
    if r:
        m = set(l for l in s.get_model() if 0 < l <= len(P))
        T = [i for i in range(len(P)) if i + 1 in m]
        loads = sorted(set(sum(1 for i in x if i + 1 in m) for x in inc))
        extra = "|T|=%d loads %s" % (len(T), loads)
    print("PH(2,%s) p=%d C=%d: %s %s t=%.1fs" % ("Z/p^2" if kind == "Z" else "F_p[eps]", p, C, res, extra, time.time() - t), flush=True)
