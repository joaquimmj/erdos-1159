"""Light-pencil CNF (mode 'out', V=(0:1:0), exceptional line l_inf) plus invariance
under g:(x,y)->(w x, w^e y), w of multiplicative order k (p prime only).
g fixes V and l_inf and permutes the verticals, so it preserves the problem.
Usage: python3 symenc.py p C k e out.cnf [vlo]"""
import sys
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from plane import Plane

p, C, k, e, out = map(lambda t: t, sys.argv[1:6])
p, C, k, e = int(p), int(C), int(k), int(e)
vlo = int(sys.argv[6]) if len(sys.argv) > 6 else 1
assert (p - 1) % k == 0
g = next(a for a in range(2, p) if all(pow(a, (p - 1) // r, p) != 1 for r in range(2, p) if (p - 1) % r == 0 and all(r % t for t in range(2, r))))
w = pow(g, (p - 1) // k, p)
P = Plane(p)
N = P.N
V = P.idx[(0, 1, 0)]
linf = P.line_of((0, 0, 1))
pool = IDPool(start_from=N + 1)
cnf = CNF()
x = lambda i: i + 1
cnf.append([-x(V)])
TV = set(P.through[V])
for j, on in enumerate(P.L):
    lits = [x(i) for i in on]
    cnf.append(lits)
    isv = j in TV and j != linf
    cnf.extend(CardEnc.atmost(lits, bound=3 if isv else C, vpool=pool, encoding=EncType.seqcounter).clauses)
    if isv and vlo > 1:
        cnf.extend(CardEnc.atleast(lits, bound=vlo, vpool=pool, encoding=EncType.seqcounter).clauses)
for i, (a, b, c) in enumerate(P.pts):
    j = P.point((w * a % p, pow(w, e, p) * b % p, c))
    cnf.extend([[-x(i), x(j)], [x(i), -x(j)]])
cnf.to_file(out)
print(out, cnf.nv, len(cnf.clauses), 'w=', w)
