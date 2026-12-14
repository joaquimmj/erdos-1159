"""Identify the G-invariant quartics (G = full stabiliser) on the |G| = 168 witnesses
(W16 cap-5 sets p = 37 s77, p = 43 s101; sweep p71 K7): the joint eigenvectors of all of G on quartic
forms, their F_p-point counts, |S cap E|, and the point count of the standard Klein quartic
x^3 y + y^3 z + z^3 x for comparison."""
import numpy as np
from collections import Counter
from curves import *
import witnesses as W

jobs = [(37, W.W16 + '/PG2_37_cap5_s77_1.txt'), (43, W.W16 + '/PG2_43_cap5_s101_1.txt'),
        (71, W.SW + '/p71_K7.txt'), (59, W.SW + '/p59_K7.txt')]
for p, rel in jobs:
    S = read_set(W.path(rel), p); G, _ = stabiliser(S, p); pl = Plane(p)
    oc = sorted(Counter(element_order(M, p) for M in G).items())
    for d in (3, 4):
        # joint semi-invariants: intersect over generators the union of eigenspaces -> do it by
        # requiring F o M proportional to F for all M: solve via iterated eigenspace intersection
        V = np.eye(len(monomials(d)), dtype=np.int64)
        fams = [V]
        for M in G[:]:
            T = form_action(M, p, d); new = []
            for B in fams:
                # restrict T to span(B): find y with T B^T y = lam B^T y
                for lam in range(1, p):
                    A = (T @ B.T - lam * B.T) % p          # N x k
                    K = nullspace(A, p)                     # vectors y (k)
                    if len(K): new.append(K @ B % p)
            fams = new
            if not fams: break
        out = []
        for B in fams:
            if len(B) == 1:
                desc = pl.describe(B[0], d, S); out.append(desc)
            else:
                out.append({'dim': len(B)})
        print('p=%d %s |S|=%d |G|=%d orders %s; degree %d: G-semi-invariant families %s' % (
            p, rel.split('/')[-1], len(S), len(G), oc, d, out), flush=True)
    if p in (37, 43, 71):
        kq = np.zeros(15, dtype=np.int64)
        mons = monomials(4)
        for m in ((3, 1, 0), (0, 3, 1), (1, 0, 3)): kq[mons.index(m)] = 1
        P = all_points(p)
        nK = int(((eval_monos(P, p, 4) @ kq) % p == 0).sum())
        print('   standard Klein quartic x^3y+y^3z+z^3x: |K(F_%d)| = %d' % (p, nK))
