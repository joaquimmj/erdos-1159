"""Bijective / near-bijective centres of smooth Weierstrass cubics in characteristic 3.
For each curve y^2 = x^3 + a2 x^2 + a4 x + a6 (smooth; j = 0 iff a2 = 0, and in char 3 j = 0 iff
supersingular) count, over ALL points O off the curve, a0(O) = #lines through O missing E(F_q) and
a1(O) = #E-unisecants through O.  Bijective centre: a1 = q+1.
Usage: nice -n 19 python3 centres3.py > ../out/centres3.txt"""
import random
import sys

from w54 import *

rng = random.Random(54)


def curves(F, nss, nord):
    q = F.q
    sq = set(int(F.mul[x, x]) for x in range(1, q))
    out = []
    # supersingular j=0: a2 = 0; split by whether -a4 is a square
    for want_ns in (True, False):
        c = 0
        for a4 in range(1, q):
            for a6 in range(q):
                if c >= nss:
                    break
                ns = int(F.neg[a4]) not in sq
                if ns == want_ns and weierstrass_smooth(F, 0, a4, a6) and rng.random() < 0.3:
                    out.append(('j0 ss, -a4 %s' % ('nonsq' if ns else 'square'), 0, a4, a6))
                    c += 1
    c = 0
    while c < nord:
        a2, a4, a6 = rng.randrange(1, q), rng.randrange(q), rng.randrange(q)
        if weierstrass_smooth(F, a2, a4, a6):
            out.append(('ordinary', a2, a4, a6))
            c += 1
    return out


for r, nss, nord, nO in [(2, 2, 3, None), (3, 2, 4, None), (4, 2, 3, None), (5, 1, 2, 2500)]:
    F = GF(3, r)
    q = F.q
    P = PlaneQ(F)
    CO = all_coords(P)
    for name, a2, a4, a6 in curves(F, nss, nord):
        E = weierstrass_points(P, CO, a2, a4, a6)
        Es = set(int(e) for e in E)
        out = [i for i in range(P.N) if i not in Es]
        if nO is not None:
            # always include the coordinate points, then a random sample
            special = [P.index(P.normv(np.array([v])))[0] for v in [(0, 1, 0), (0, 0, 1), (1, 0, 0)]]
            out = [o for o in special if o not in Es] + rng.sample(out, nO)
        a0, a1 = a0_all(P, CO, E, out)
        bij = int(np.sum(a1 == q + 1))
        near = int(np.sum(a0 <= 1))
        Oxdir = int(P.index(P.normv(np.array([(0, 1, 0)])))[0])
        i0 = out.index(Oxdir) if Oxdir in out else None
        print('q=%3d %-22s (a2,a4,a6)=(%d,%d,%d) |E|=%3d  #O=%d: bijective %d, a0<=1: %d, min a0 %d, '
              'mean a0/(q+1) %.3f, mean a1/(q+1) %.3f, max a1 %d; centre (0:1:0): a0=%s a1=%s' % (
                  q, name, a2, a4, a6, len(E), len(out), bij, near, a0.min(), a0.mean() / (q + 1),
                  a1.mean() / (q + 1), a1.max(), a0[i0] if i0 is not None else '-', a1[i0] if i0 is not None else '-'))
        sys.stdout.flush()
