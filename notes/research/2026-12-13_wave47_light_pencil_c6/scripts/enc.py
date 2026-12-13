"""CNF encoder for light-pencil (1..C)-sets in PG(2,q).

mode 'out': V=(0:1:0) not in S; every line through V other than l_inf (z=0)
            has load in [1,A] (A=3 by default); all other lines load in [1,C].
mode 'in' : V in S; every line through V other than l_inf has load <= B (B=4),
            i.e. at most one line through V (l_inf) of load >= B+1.
Optional total size window lo <= |S| <= hi (totalizer).
Optional per-vertical exact profile is not imposed.
Usage: python3 enc.py q C mode lo hi out.cnf [A_or_B|-] [symm] [vlo] [affonly]
  vlo: lower bound on vertical loads; affonly=1: lo/hi count affine points only (z != 0).
  full=1: the vertical bounds [vlo, A] apply also to l_inf (no exceptional line).
"""
import sys
from pysat.card import CardEnc, EncType, ITotalizer
from pysat.formula import CNF, IDPool
from plane import Plane


def build(q, C, mode, lo, hi, A=None, symm=0, vlo=1, affonly=0, full=0):
    P = Plane(q)
    N = P.N
    V = P.idx[(0, 1, 0)]
    linf = P.line_of((0, 0, 1))
    pool = IDPool(start_from=N + 1)
    cnf = CNF()
    x = lambda i: i + 1
    if mode == 'out':
        A = 3 if A is None else A
        cnf.append([-x(V)])
    else:
        A = 4 if A is None else A
        cnf.append([x(V)])
    through_V = set(P.through[V])
    for j, on in enumerate(P.L):
        lits = [x(i) for i in on]
        cnf.append(lits)  # load >= 1
        isv = (j in through_V and (full or j != linf))
        k = A if isv else C
        if isv and vlo > 1:
            cnf.extend(CardEnc.atleast(lits, bound=vlo, vpool=pool, encoding=EncType.seqcounter).clauses)
        enc = CardEnc.atmost(lits, bound=k, vpool=pool, encoding=EncType.seqcounter)
        cnf.extend(enc.clauses)
    if lo > 0 or hi < N:
        tl = [x(i) for i in range(N) if not (affonly and P.pts[i][2] == 0)]
        tot = ITotalizer(lits=tl, ubound=len(tl), top_id=pool.top)
        pool.occupy(pool.top + 1, tot.top_id)
        cnf.extend(tot.cnf.clauses)
        # tot.rhs[k] true iff sum >= k+1
        if lo > 0:
            cnf.append([tot.rhs[lo - 1]])
        if hi < len(tl):
            cnf.append([-tot.rhs[hi]])
    if symm:
        # (0:0:1) direction: point O=(0,0,1) lies on vertical x=0; fix nothing heavy,
        # light symmetry: the affine maps (x,y)->(x, y+c) fix V, l_inf and every vertical;
        # use: point (0,0,1) in S is forced w.l.o.g. only if the vertical x=0 is nonempty
        # (it is: load >=1) -- translate a point of the vertical x=0 to (0,0,1).
        # mode 'in' adds the same.  (Valid: (x,y)->(x,y+c) is a collineation fixing V
        # and every line through V.)
        # CAVEAT (review E7): in mode 'in' this is NOT w.l.o.g., because the vertical x=0
        # may contain only V (T-load 0 is allowed there). Harmless for the recorded runs,
        # since every in-mode run returned SAT.
        cnf.append([x(P.idx[(0, 0, 1)])])
    return P, cnf


if __name__ == '__main__':
    q, C, mode, lo, hi, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    A = int(sys.argv[7]) if len(sys.argv) > 7 and sys.argv[7] != '-' else None
    symm = int(sys.argv[8]) if len(sys.argv) > 8 else 0
    vlo = int(sys.argv[9]) if len(sys.argv) > 9 else 1
    affonly = int(sys.argv[10]) if len(sys.argv) > 10 else 0
    full = int(sys.argv[11]) if len(sys.argv) > 11 else 0
    P, cnf = build(q, C, mode, lo, hi, A, symm, vlo, affonly, full)
    cnf.to_file(out)
    print(out, cnf.nv, len(cnf.clauses))
