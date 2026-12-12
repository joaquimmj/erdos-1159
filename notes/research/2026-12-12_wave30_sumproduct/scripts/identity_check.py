"""Check of the projection identity (Lemma 2):  E(A) = (1/q) * sum_{m in l_inf} E(r_m) - |A|^4/q,
r_m = fibre-count function of A along the q+1 parallel classes, E(r) = sum_{b1+b2=b3+b4} r r r r."""
import os, numpy as np
from gf import GF, Plane, read_witness
from energy import affine_part, energy, all_lines
from constructions import two_graph

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))


def energy1(F, r):
    q = F.q
    s = np.zeros(q)
    for a in range(q):
        for b in range(q):
            s[F.add[a, b]] += r[a] * r[b]
    return float((s ** 2).sum())


def check(F, pts, Ls):
    q = F.q
    for L in Ls:
        A = affine_part(F, pts, L)
        n = len(A)
        tot = 0.0
        for t in list(range(q)) + ['v']:
            r = np.zeros(q)
            for x, y in A:
                b = x if t == 'v' else F.sub(y, F.mul[t, x])
                r[b] += 1
            tot += energy1(F, r)
        lhs = energy(F, A)
        rhs = tot / q - n ** 4 / q
        print('q=%d line %s |A|=%d  E(A)=%.0f  identity RHS=%.3f' % (q, L, n, lhs, rhs))


if __name__ == '__main__':
    F = GF(3, 3); Pl = Plane(F)
    S = two_graph(Pl); S = S + [Pl.idx[(0, 1, 0)]]
    check(F, [Pl.pts[i] for i in S], [(0, 0, 1), (1, 2, 1)])
    F = GF(13)
    pts = [tuple(v) for v in read_witness(os.path.join(ROOT, 'results/q13_cap5.txt'))]
    check(F, pts, [(0, 0, 1), (3, 5, 1)])
