# CNF generator for the tangent-free branch (shape B) and the pencil-3 shape (shape A) of a (1..C)-set in PG(2,q).
#   B0  : R = (0:1:0) not in S; every column x = c has exactly 2 affine points; S∩ℓ∞ free (load of ℓ∞ in [1,C]).
#   Ble2: R not in S; every line through R (the q columns and ℓ∞) has load >= 2, and the total excess
#         eps = sum_{L∋R}(x_L - 2) = |S| - 2q - 2 is <= 2   (contains the exact case eps = 0).
#   A   : O = (0:1:0) in S; ℓ∞ ∩ S = {O}; every column has exactly 2 affine points (|S| = 2q + 1).
# All other lines: load in [1, C].
# Symmetry breaking (valid in all three shapes: every column carries >= 2 affine points; the group
#   (x,y) -> (ax+c, by+mx+d) fixes R/O, ℓ∞ and the column family): (0,0), (0,1), (1,0) in S.
# Optional cube: assumption-free unit clauses fixing the second point of column 1 to (1,v)  [shapes A, B0: exact],
#   given as  --cube v .
import sys, argparse
from pysat.formula import IDPool, CNF
from pysat.card import CardEnc, EncType, ITotalizer
from plane import Plane

def build(q, shape, C=4, cube=None, symbreak=True):
    P = Plane(q); pool = IDPool(start_from=P.N + 1); v = lambda i: i + 1
    cl = []
    def rng(lits, lo, hi):
        if lo >= 1 and lo == 1: cl.append(list(lits))
        elif lo > 1: cl.extend(CardEnc.atleast(lits=lits, bound=lo, vpool=pool, encoding=EncType.seqcounter).clauses)
        if hi < len(lits): cl.extend(CardEnc.atmost(lits=lits, bound=hi, vpool=pool, encoding=EncType.seqcounter).clauses)
    R = P.R
    if shape == 'A': cl.append([v(R)])
    else: cl.append([-v(R)])
    for L in P.lines.values(): rng([v(i) for i in L], 1, C)
    infl = [v(i) for i in P.inf if i != R]
    if shape == 'A':
        for i in infl: cl.append([-i])
        for col in P.cols: rng([v(i) for i in col], 2, 2)
    elif shape == 'B0':
        rng(infl, 1, C)
        for col in P.cols: rng([v(i) for i in col], 2, 2)
    elif shape == 'Ble2':
        exc = []
        for lits in [[v(i) for i in col] for col in P.cols] + [infl]:
            rng(lits, 2, C)
            t = ITotalizer(lits=lits, ubound=4, top_id=pool.top); cl.extend(t.cnf.clauses); pool.occupy(pool.top + 1, t.top_id); pool.top = t.top_id
            exc += [t.rhs[2], t.rhs[3]]            # count>=3 -> rhs[2], count>=4 -> rhs[3]
        cl.extend(CardEnc.atmost(lits=exc, bound=2, vpool=pool, encoding=EncType.seqcounter).clauses)
    else: raise ValueError(shape)
    if symbreak:
        for (x, y) in [(0, 0), (0, 1), (1, 0)]: cl.append([v(x * q + y)])
    if cube is not None:
        for y in range(1, q): cl.append([v(q + y)] if y == cube else [-v(q + y)])
    nv = max(max(abs(l) for l in c) for c in cl)
    return P, nv, cl

def dimacs(nv, cl, fn):
    with open(fn, 'w') as f:
        f.write(f"p cnf {nv} {len(cl)}\n")
        for c in cl: f.write(' '.join(map(str, c)) + ' 0\n')

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('q', type=int); ap.add_argument('shape'); ap.add_argument('out')
    ap.add_argument('--C', type=int, default=4); ap.add_argument('--cube', type=int); a = ap.parse_args()
    P, nv, cl = build(a.q, a.shape, a.C, a.cube); dimacs(nv, cl, a.out); print(a.out, nv, len(cl))
