"""Data only: can pruning of the Prop O set (char-3 two-graph + supersingular cubic with bijective centre)
reach a minimal set with cap 6 while keeping the q/3 Prop-O points?  Orders: random, and 'top-line first'
(points on the most lines of load 7 first).
Usage: nice -n 19 python3 cap6_try.py > ../out/cap6_try.txt"""
import random
import sys

from w54 import *

rng = random.Random(606)
for r, ng in [(3, 40), (4, 25), (5, 6)]:
    F = GF(3, r)
    q = F.q
    sq = set(int(F.mul[x, x]) for x in range(1, q))
    nu = next(x for x in range(1, q) if x not in sq)
    P, T, _ = SA_family(F, 1)
    CO = all_coords(P)
    Tidx = P.index(P.normv(np.array(T, dtype=np.int64)))
    L = loads_idx(P, Tidx, CO)
    k = {int(t): int(np.sum(L[P.lines_through(tuple(CO[t]))] == 1)) for t in Tidx}
    tmax = max(k, key=lambda t: k[t])
    E = weierstrass_points(P, CO, 0, int(F.neg[nu]), 0)
    O = int(P.index(P.normv(np.array([(0, 1, 0)])))[0])
    caps = []
    best = None
    n7 = []
    for _ in range(ng):
        st, S, L2, propO, gTs, R, Es = prop_o_gen(P, CO, F, rng, Tidx, tmax, E, O, trials=1)
        n7.append(int(np.sum(L2 == 7)))
        Sl = sorted(S)
        top = {x: int(np.sum(L2[P.lines_through(tuple(CO[x]))] == L2.max())) for x in Sl}
        orders = []
        for _ in range(3):
            o = Sl[:]
            rng.shuffle(o)
            orders.append(('rand', o))
        orders.append(('top-first', sorted(Sl, key=lambda x: (-top[x], rng.random()))))
        for name, o in orders:
            Sm, Lm = prune(P, CO, Sl, L2, o)
            nE, nE1, kd = ess_profile(P, CO, Sm, Lm, Es)
            caps.append(int(Lm.max()))
            key = (-int(Lm.max()), nE1)
            if best is None or key > best[0]:
                best = (key, name, len(Sm), nE, nE1, int(np.sum(Lm == Lm.max())))
    print('q=%d: %d random g, S\' has %s lines of load 7 (min..max); minimal-set caps over %d prunings: %s; '
          'best: cap %d via %s, |Smin|=%d, essE=%d, exactly-1=%d, #top lines=%d' % (
              q, ng, '%d..%d' % (min(n7), max(n7)), len(caps), dict(zip(*np.unique(caps, return_counts=True))),
              -best[0][0], best[1], best[2], best[3], best[4], best[5]))
    sys.stdout.flush()
