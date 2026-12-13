# Independent cross-check of the enumerator verdicts with a SAT solver: a fresh naive encoding
# (no shared code with enum.c): R notin S, column loads, ell_inf load, all other lines in [1,C],
# Ble2 excess <= 2 via explicit "column has >= 3 / >= 4" indicator variables; symmetry breaking as in enum.c.
import sys, itertools, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from gf import GF
q, C, shape = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
F = GF(q); pool = IDPool()
P = lambda x, y: pool.id(('a', x, y)); Sl = lambda m: pool.id(('s', m))
cl = []
def card(lits, lo, hi):
    if lo >= 1: cl.extend(CardEnc.atleast(lits, bound=lo, vpool=pool, encoding=EncType.seqcounter).clauses)
    if hi < len(lits): cl.extend(CardEnc.atmost(lits, bound=hi, vpool=pool, encoding=EncType.seqcounter).clauses)
for m in range(q):
    for b in range(q):
        card([P(x, F.add[F.mul[m][x]][b]) for x in range(q)] + [Sl(m)], 1, C)
inf = [Sl(m) for m in range(q)]
if shape == 'B0':
    for x in range(q): card([P(x, y) for y in range(q)], 2, 2)
    card(inf, 1, C)
else:
    ind = []
    for lits in [[P(x, y) for y in range(q)] for x in range(q)] + [inf]:
        card(lits, 2, C)
        for t in (3, 4):   # indicator z_t -> true whenever >= t of lits are true:  for every t-subset: AND -> z
            z = pool.id(('ind', tuple(lits), t)); ind.append(z)
            for sub in itertools.combinations(lits, t): cl.append([-l for l in sub] + [z])
    card(ind, 0, 2)
for (x, y) in [(0, 0), (0, 1), (1, 0)]: cl.append([P(x, y)])
t0 = time.time(); s = Cadical153(bootstrap_with=cl); r = s.solve()
print(q, C, shape, 'SAT' if r else 'UNSAT', f'{time.time()-t0:.1f}s', 'vars', pool.top, 'clauses', len(cl))
