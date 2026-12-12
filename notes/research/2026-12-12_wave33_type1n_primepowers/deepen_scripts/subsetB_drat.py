"""DRAT-certified check: no blocking subset of S_B (Theorem B, c1=1, c2=t, c3=1+t) has cap <= C.

Own encoding (independent of sat_shape.py): one variable per point of S_B; for every line L of PG(2,q):
at least one chosen point of S_B on L, at most C (sequential counter).  Lines meeting S_B in < 1 point
would make the instance trivially UNSAT (there are none, S_B is blocking).
Writes <out>.cnf and <out>.drat; the DRAT file is checked by drat-trim (separately compiled).
usage: python3 subsetB_drat.py r C out_prefix
"""
import sys
from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
from pg2 import GF2r, Plane

r, C, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
F = GF2r(r); P = Plane(F); q = F.q
cs = [1, 2, 3]
SB = {P.norm(0, 1, 0)}
for c in cs:
    for x in range(q):
        SB.add(P.aff(x, F.mul(c, F.mul(x, x))))
SB = sorted(SB)
assert len(SB) == 3 * q - 1
h = P.hist(SB); print("S_B hist", h)
pool = IDPool(); v = {p: pool.id(p) for p in SB}
cnf = CNF()
for L in P.lines:
    lits = [v[p] for p in L if p in v]
    cnf.append(lits)
    if len(lits) > C:
        cnf.extend(CardEnc.atmost(lits, C, vpool=pool, encoding=EncType.seqcounter).clauses)
cnf.to_file(out + ".cnf")
with Solver(name="cadical153", bootstrap_with=cnf.clauses, with_proof=True) as s:
    res = s.solve()
    print("q=%d C=%d vars=%d clauses=%d result=%s" % (q, C, pool.top, len(cnf.clauses), "SAT" if res else "UNSAT"))
    if not res:
        with open(out + ".drat", "w") as f:
            for l in s.get_proof():
                f.write(l + "\n")
