"""CNF: a (1..C)-set S of PG(2,q) whose pencil at O = (0:1:0) has a prescribed profile.

usage: python3 ladder_cnf.py q sigma a1,a2,...,aC out.cnf [C]
  sigma = [O in S]; a_k = number of lines through O with |S cap L| = k.

Encoding.  Every line gets an exact unary counter c_j <-> (at least j of its points in S),
j = 1..C+1, built with full equivalences c_{i,j} <-> c_{i-1,j} or (c_{i-1,j-1} and x_i);
we assert c_1 and not c_{C+1}.  For a line through O, e_k := c_k and not c_{k+1};
for each k exactly a_k of the q+1 pencil lines have e_k (sequential-counter equals).

Symmetry breaking (memo Section 2).  The stabiliser of O induces PGL(2,q) on the pencil
(3-transitive), so the three largest loads k0 >= k1 >= k2 of the profile may be put on
x=0, x=1 and l_inf.  The kernel (x,y) -> (x, b y + c x + d) fixes every line through O,
is 2-transitive on the affine points of x=0 and then (c free) transitive on those of x=1:
so (0,0),(0,1) in S if k0 - sigma >= 2 and (1,0) in S if k1 - sigma >= 1.
"""
import sys
from pysat.card import CardEnc, EncType
from pysat.formula import CNF
from plane import Plane


def build(q, sigma, a, C=4, breaking=True, P=None):
    P = P or Plane(q)
    N = P.N
    cnf = CNF()
    top = [N]

    def new():
        top[0] += 1
        return top[0]

    def AND(u, v):
        w = new()
        cnf.extend([[-w, u], [-w, v], [w, -u, -v]])
        return w

    def OR(u, v):
        w = new()
        cnf.extend([[w, -u], [w, -v], [-w, u, v]])
        return w

    T, F_ = new(), None
    cnf.append([T])
    F_ = -T
    O = P.point((0, 1, 0))
    linf = P.line_of((0, 0, 1))
    x0 = P.line_of((1, 0, 0))
    x1 = P.line_of((1, 0, P.F.neg[1]))
    pencil = P.through[O]
    assert linf in pencil and x0 in pencil and x1 in pencil
    cnf.append([O + 1] if sigma else [-(O + 1)])
    cnt = {}
    for j, on in enumerate(P.L):
        c = [T] + [F_] * (C + 1)        # c[j]: at least j of the prefix
        for i in on:
            xi = i + 1
            nc = [T]
            for t in range(1, C + 2):
                prev, prevm = c[t], c[t - 1]
                if prevm == F_:
                    nc.append(prev)
                    continue
                if prevm == T:
                    piece = xi
                else:
                    piece = AND(prevm, xi)
                if prev == F_:
                    nc.append(piece)
                else:
                    nc.append(OR(prev, piece))
            c = nc
        cnf.append([c[1]])
        cnf.append([-c[C + 1]])
        cnt[j] = c
    # pencil profile
    e = {}
    for j in pencil:
        for k in range(1, C + 1):
            e[(j, k)] = AND(cnt[j][k], -cnt[j][k + 1])
    loads = sorted([k for k in range(1, C + 1) for _ in range(a[k - 1])], reverse=True)
    fixed = {}
    if breaking:
        fixed = {x0: loads[0], x1: loads[1], linf: loads[2]}
        for j, k in fixed.items():
            cnf.append([e[(j, k)]])
    for k in range(1, C + 1):
        need = a[k - 1] - sum(1 for v in fixed.values() if v == k)
        lits = [e[(j, k)] for j in pencil if j not in fixed]
        enc = CardEnc.equals(lits, bound=need, top_id=top[0], encoding=EncType.seqcounter) \
            if 0 < need < len(lits) else None
        if need == 0:
            cnf.extend([[-l] for l in lits])
        elif need == len(lits):
            cnf.extend([[l] for l in lits])
        else:
            top[0] = max(top[0], enc.nv)
            cnf.extend(enc.clauses)
    if breaking:
        if loads[0] - sigma >= 2:
            cnf.append([P.point((0, 0, 1)) + 1])
            cnf.append([P.point((0, 1, 1)) + 1])
        if loads[1] - sigma >= 1:
            cnf.append([P.point((1, 0, 1)) + 1])
    return P, cnf


if __name__ == '__main__':
    q, sigma = int(sys.argv[1]), int(sys.argv[2])
    a = tuple(int(t) for t in sys.argv[3].split(','))
    out = sys.argv[4]
    C = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    P, cnf = build(q, sigma, a, C)
    cnf.to_file(out, comments=['c ladder q=%d sigma=%d a=%s C=%d N=%d' % (q, sigma, a, C, P.N)])
    print(out, cnf.nv, len(cnf.clauses))
