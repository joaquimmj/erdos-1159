"""Exact two-graph shape B0 in PG(2,p): S = A u T, R = (0:1:0) not in S, every column x = c has exactly two
affine points of S, T = S n l_inf (slope points), every line has load in [1, C].
Symmetry breaking (valid since every column has 2 affine points): (0,0), (0,1), (1,0) in S
(translate y, scale y, shear y -> y + m x which fixes column 0).
Run under an outer `timeout` (CaDiCaL cannot be interrupted from pysat).
Usage: python3 cb_sat.py p C  -> prints SAT/UNSAT and the witness (affine pairs per column, T)."""
import sys, time, json
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def build(p, C):
    pool = IDPool()
    a = lambda x, y: pool.id(('a', x, y))
    t = lambda m: pool.id(('t', m))
    cls = []
    for x in range(p):
        cls += CardEnc.equals([a(x, y) for y in range(p)], 2, vpool=pool, encoding=EncType.seqcounter).clauses
    for m in range(p):
        for b in range(p):
            lits = [a(x, (m * x + b) % p) for x in range(p)] + [t(m)]
            cls.append(lits)
            cls += CardEnc.atmost(lits, C, vpool=pool, encoding=EncType.seqcounter).clauses
    inf = [t(m) for m in range(p)]
    cls.append(inf)
    cls += CardEnc.atmost(inf, C, vpool=pool, encoding=EncType.seqcounter).clauses
    cls += [[a(0, 0)], [a(0, 1)], [a(1, 0)]]
    return pool, cls, a, t

def main(p, C):
    pool, cls, a, t = build(p, C)
    s = Solver(name='cadical195', bootstrap_with=cls)
    t0 = time.time(); res = s.solve(); dt = time.time() - t0
    if res:
        mdl = set(l for l in s.get_model() if l > 0)
        cols = [[y for y in range(p) if a(x, y) in mdl] for x in range(p)]
        T = [m for m in range(p) if t(m) in mdl]
        # independent check of all loads
        loads = []
        for m in range(p):
            for b in range(p):
                loads.append(sum(1 for x in range(p) if (m * x + b) % p in cols[x]) + (m in T))
        loads += [2] * p + [len(T)]
        assert 1 <= min(loads) and max(loads) <= C
        print(f"p={p} C={C}: SAT ({dt:.1f}s) max load {max(loads)} |T|={len(T)} cols={json.dumps(cols)} T={T}", flush=True)
    else:
        print(f"p={p} C={C}: UNSAT ({dt:.1f}s)", flush=True)

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
