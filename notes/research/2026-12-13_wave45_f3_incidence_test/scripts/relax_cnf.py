"""CNF for the load-window relaxations R[lo,hi] of a pencil profile at O = (0:1:0) in PG(2,q).

usage: python3 relax_cnf.py q sigma a1,a2,a3,a4 lo hi out.cnf      (hi = 'inf' for no upper bound)

Constraints:
  * O in S iff sigma = 1;
  * the q+1 lines through O carry EXACTLY the profile loads (a_k lines of load k), as in the
    original problem;
  * every line not through O has load in [lo, hi] (the original problem is lo = 1, hi = 4).

Every set with the pencil profile at O satisfies all mod-3 incidence consequences (memo §2), so
these windows interpolate between the pure-F_3 model (lo = 0, hi = inf: only the pencil) and the
exact problem (lo = 1, hi = 4).

Encoding: exact unary counters (full equivalences) c_j <-> (load >= j) per line; for the q-2
pencil lines not fixed by symmetry breaking, indicators e_k = c_k & ~c_{k+1} with sequential-counter
equalities.  Symmetry breaking (valid because all constraints are invariant under the stabiliser of
O): the three largest loads k0 >= k1 >= k2 go on x=0, x=1, l_inf; (0,0),(0,1) in S if k0-sigma >= 2;
(1,0) in S if k1-sigma >= 1 (kernel (x,y) -> (x, by+cx+d)).  Same argument as W43 / W38 scheme A.
"""
import sys
from pysat.card import CardEnc, EncType
from pysat.formula import CNF
from plane import Plane


def build(q, sigma, a, lo, hi, P=None, breaking=True):
    P = P or Plane(q)
    N = P.N
    cnf = CNF()
    top = [N]

    def new():
        top[0] += 1
        return top[0]

    T = new()
    cnf.append([T])
    O = P.point((0, 1, 0))
    linf = P.line_of((0, 0, 1))
    x0 = P.line_of((1, 0, 0))
    x1 = P.line_of((1, 0, P.F.neg[1]))
    pencil = P.through[O]
    assert linf in pencil and x0 in pencil and x1 in pencil
    cnf.append([O + 1] if sigma else [-(O + 1)])

    def counter(on, H):
        """c[0..H]: c[j] <-> at least j points of 'on' in S (c[0] = True)."""
        c = [T] + [-T] * H
        for i in on:
            xi = i + 1
            nc = [T]
            for t in range(1, H + 1):
                prev, prevm = c[t], c[t - 1]
                # nc_t <-> prev or (prevm and xi)
                if prevm == -T:
                    nc.append(prev)
                    continue
                if prev == T:
                    nc.append(T)
                    continue
                w = new()
                # w -> prev or prevm ; w -> prev or xi ; prev -> w ; prevm & xi -> w
                cnf.append([-w, prev, prevm] if prev != -T else [-w, prevm])
                cnf.append([-w, prev, xi] if prev != -T else [-w, xi])
                if prev != -T:
                    cnf.append([-prev, w])
                cnf.append([-prevm, -xi, w] if prevm != T else [-xi, w])
                nc.append(w)
            c = nc
        return c

    loads = sorted([k for k in range(1, 5) for _ in range(a[k - 1])], reverse=True)
    k0, k1, k2 = loads[:3]
    rest = {k: a[k - 1] for k in range(1, 5)}
    for k in (k0, k1, k2):
        rest[k] -= 1
    free_pencil = [j for j in pencil if j not in (x0, x1, linf)]
    ind = {k: [] for k in range(1, 5)}
    for j, on in enumerate(P.L):
        if j in pencil:
            c = counter(on, 5)
            if j in (x0, x1, linf):
                k = {x0: k0, x1: k1, linf: k2}[j]
                cnf.append([c[k]])
                cnf.append([-c[k + 1]])
            else:
                for k in range(1, 5):
                    e = new()
                    cnf.extend([[-e, c[k]], [-e, -c[k + 1]], [e, -c[k], c[k + 1]]])
                    ind[k].append(e)
        else:
            if hi is None:
                if lo >= 1:
                    c = counter(on, lo)
                    cnf.append([c[lo]])
            else:
                c = counter(on, hi + 1)
                if lo >= 1:
                    cnf.append([c[lo]])
                cnf.append([-c[hi + 1]])
    for k in range(1, 5):
        e = CardEnc.equals(ind[k], bound=rest[k], top_id=top[0], encoding=EncType.seqcounter)
        top[0] = max(top[0], e.nv)
        cnf.extend(e.clauses)
    if breaking:
        if k0 - sigma >= 2:
            cnf.append([P.point((0, 0, 1)) + 1])
            cnf.append([P.point((0, 1, 1)) + 1])
        if k1 - sigma >= 1:
            cnf.append([P.point((1, 0, 1)) + 1])
    return P, cnf


if __name__ == '__main__':
    q, sigma = int(sys.argv[1]), int(sys.argv[2])
    a = tuple(int(t) for t in sys.argv[3].split(','))
    lo = int(sys.argv[4])
    hi = None if sys.argv[5] == 'inf' else int(sys.argv[5])
    P, cnf = build(q, sigma, a, lo, hi)
    cnf.to_file(sys.argv[6], comments=['c relax q=%d sigma=%d a=%s window=[%d,%s]' % (q, sigma, a, lo, hi)])
