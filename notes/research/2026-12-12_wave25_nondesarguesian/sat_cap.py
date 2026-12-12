#!/usr/bin/env python3
"""Plain SAT encoding (no symmetry breaking) of "some point set meets every line in 1..C points".
One Boolean per point; per line: a clause (at least one) and a totalizer at-most-C (python-sat).
Writes DIMACS (for an external solver / DRAT) and optionally runs CaDiCaL 1.5 from python-sat.
The in-process interrupt did not stop the solver in our runs; bound the run with coreutils `timeout`.

usage: timeout T python3 sat_cap.py NAME C OUT.cnf [RUN(0/1)]
"""
import sys, time
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
import planes


def encode(lines, C):
    N = len(lines)
    pool = IDPool(start_from=N + 1)
    cnf = CNF()
    for L in lines:
        lits = [p + 1 for p in L]
        cnf.append(lits)
        am = CardEnc.atmost(lits=lits, bound=C, vpool=pool, encoding=EncType.totalizer)
        cnf.extend(am.clauses)
    return cnf


if __name__ == "__main__":
    name, C, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    secs = float(sys.argv[4]) if len(sys.argv) > 4 else 0   # nonzero: run the solver
    lines = planes.build(name)
    cnf = encode(lines, C)
    cnf.to_file(out)
    print("# %s C=%d vars=%d clauses=%d" % (name, C, cnf.nv, len(cnf.clauses)), flush=True)
    if secs > 0:
        from pysat.solvers import Solver
        s = Solver(name="cadical153", bootstrap_with=cnf.clauses)
        t0 = time.time()
        r = s.solve()
        print("RESULT", {True: "SAT", False: "UNSAT", None: "UNKNOWN"}[r], "%.0fs" % (time.time() - t0))
        if r:
            m = s.get_model()
            print(" ".join(str(p) for p in range(len(lines)) if m[p] > 0))
