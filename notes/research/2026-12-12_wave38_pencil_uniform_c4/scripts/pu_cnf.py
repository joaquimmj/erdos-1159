"""CNF for pencil-restricted (1..C)-sets of PG(2,q).

usage: python3 pu_cnf.py q C variant Oin out.cnf
  variant: U3      all q+1 lines through O have load exactly 3
           U3m1    all lines through O except l_inf have load exactly 3 (l_inf free in 1..C)
           U23     every line through O has load in {2,3}, and line x=0 has load 3
           U34     every line through O has load in {3,4}
           Uk:K    all lines through O have load exactly K (any K)
  Oin: 1 (O in S) or 0 (O not in S)

O = (0:1:0) (vertical direction).  Symmetry breaking (valid for the
listed variants, see memo section 3): affine points (0,0), (0,1), (1,0) in S.
The maps (x,y) -> (x, b y + d) and (x,y) -> (x, y + c x) fix every line
through O, and PGL(2,q) acts 3-transitively on the pencil of O.
"""
import sys
from pysat.card import CardEnc, EncType
from pysat.formula import CNF
from plane import Plane


def build(q, C, variant, Oin, breaking=True, srange=None, norm2=False, cube=None, frob=False):
    P = Plane(q)
    F = P.F
    N = P.N
    var = lambda i: i + 1
    top = N
    cnf = CNF()
    O = P.point((0, 1, 0))
    linf = P.line_of((0, 0, 1))
    x0 = P.line_of((1, 0, 0))
    pencil = P.through[O]
    assert linf in pencil and x0 in pencil

    def card(lits, lo, hi):
        nonlocal top
        if lo >= 1:
            if lo == 1:
                cnf.append(lits)
            else:
                e = CardEnc.atleast(lits, bound=lo, top_id=top, encoding=EncType.seqcounter)
                top = max(top, e.nv)
                cnf.extend(e.clauses)
        if hi < len(lits):
            e = CardEnc.atmost(lits, bound=hi, top_id=top, encoding=EncType.seqcounter)
            top = max(top, e.nv)
            cnf.extend(e.clauses)

    # O
    cnf.append([var(O)] if Oin else [-var(O)])
    for j, on in enumerate(P.L):
        lits = [var(i) for i in on]
        lo, hi = 1, C
        if j in pencil:
            if variant == 'U3':
                lo, hi = 3, 3
            elif variant == 'U3m1':
                if j != linf:
                    lo, hi = 3, 3
            elif variant == 'U23':
                lo, hi = (3, 3) if j == x0 else (2, 3)
            elif variant == 'U34':
                lo, hi = 3, 4
            elif variant.startswith('Uk:'):
                K = int(variant[3:])
                lo, hi = K, K
            else:
                raise ValueError(variant)
        card(lits, lo, min(hi, C))
    if srange is not None:
        card([var(i) for i in range(N)], srange[0], srange[1])
    if frob:
        # restrict to sets invariant under the Frobenius x -> x^p (positive-control searches only)
        p = F.p
        def fr(a):
            r = 1
            for _ in range(p):
                r = F.mul[r][a]
            return r
        for i, v in enumerate(P.pts):
            j = P.point(tuple(fr(c) for c in v))
            if j != i:
                cnf.append([-var(i), var(j)])
    if norm2:
        # U3 only: S meets x=0 in (0,0),(0,1) and l_inf in O,(1:0:0),(1:1:0)  (memo 3.1, scheme B)
        for v in [(0, 0, 1), (0, 1, 1), (1, 0, 0), (1, 1, 0)]:
            cnf.append([var(P.point(v))])
        if cube is not None:      # cube: the pair of y-values on the vertical x=1
            for y in range(q):
                lit = var(P.point((1, y, 1)))
                cnf.append([lit] if y in cube else [-lit])
    elif breaking:
        for (x, y) in [(0, 0), (0, 1), (1, 0)]:
            cnf.append([var(P.point((x, y, 1)))])
    return P, cnf, N


if __name__ == '__main__':
    q, C, variant, Oin, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), sys.argv[5]
    extra = sys.argv[6:]
    brk = 'nobreak' not in extra
    sr = None
    for e in extra:
        if e.startswith('s='):
            a, b = e[2:].split('-')
            sr = (int(a), int(b))
    norm2 = any(e.startswith('norm2') for e in extra)
    cube = None
    for e in extra:
        if e.startswith('norm2:'):
            cube = tuple(int(u) for u in e[6:].split(','))
    P, cnf, N = build(q, C, variant, Oin, brk, sr, norm2, cube, 'frob' in extra)
    cnf.to_file(out, comments=['c pencil-uniform q=%d C=%d %s Oin=%d break=%s s=%s norm2=%s cube=%s N=%d' % (q, C, variant, Oin, brk, sr, norm2, cube, N)])
    print(out, 'vars', cnf.nv, 'clauses', len(cnf.clauses))
