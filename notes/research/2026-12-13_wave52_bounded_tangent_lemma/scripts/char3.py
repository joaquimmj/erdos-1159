"""Characteristic-3 calibration (q = 9, 27, 81, 243).
(1) The two-graph S_q = {(x, x^3)} u {(x, nu x^3)} u {(0:1:0)} (nu a non-square): loads, tangent
    degrees of its points (all essential; expected about q/3 tangents each).
(2) Union + greedy pruning with a random smooth cubic E over F_q (same procedure as union_prune.py):
    does pruning give Theta(q) essential points on a smooth cubic in characteristic 3 too?
Usage: python3 char3.py > ../out/char3.txt"""
import random
import sys

from gfq import *
from centres import ev, smooth

rng = random.Random(3333)


def twograph(F):
    q = F.q
    m = F.mul
    sq = set(int(m[x, x]) for x in range(1, q))
    nu = next(x for x in range(1, q) if x not in sq)
    S = set()
    P = PlaneQ(F)
    for x in range(q):
        c = int(m[m[x, x], x])
        S.add(P.norm((1, x, c)))
        S.add(P.norm((1, x, int(m[nu, c]))))
    S.add((0, 1, 0))
    return P, sorted(S)


def rand_g(P):
    q = P.q
    while True:
        g = [[rng.randrange(q) for _ in range(3)] for _ in range(3)]
        if P.det(g):
            return g


def run(r):
    F = GF(3, r)
    q = F.q
    P, T = twograph(F)
    L = P.loads(T)
    k = np.array([int(np.sum(L[P.lines_through(t)] == 1)) for t in T])
    print('q=%d two-graph |S|=%d loads %d..%d ; tangent degrees: min %d mean %.2f max %d  (q/3 = %.1f); '
          'load profile %s' % (q, len(T), L.min(), L.max(), k.min(), k.mean(), k.max(), q / 3,
                               np.bincount(L)[1:].tolist()))
    pts = P.points() if q <= 81 else None
    for rep in range(2 if q <= 81 else 1):
        # random smooth cubic
        while True:
            coef = [rng.randrange(q) for _ in range(10)]
            if pts is not None:
                X = [pt for pt in pts if ev(F, coef, pt) == 0]
            else:
                X = [P.unindex(i) for i in range(P.N) if ev(F, coef, P.unindex(i)) == 0]
            if abs(len(X) - (q + 1)) <= 2 * q ** 0.5 + 1 and smooth(F, coef, X):
                break
        Xs = set(X)
        best = None
        for _ in range(20):
            g = rand_g(P)
            gT = P.apply(g, T)
            mm = sum(1 for x in gT if x in Xs)
            if best is None or mm < best[0]:
                best = (mm, gT)
        mm, gT = best
        kg = dict(zip(gT, k))
        S = sorted(set(gT) | Xs)
        L2 = P.loads(S)
        Sset = set(S)
        order = [x for x in gT if x not in Xs]
        rng.shuffle(order)
        order.sort(key=lambda x: kg[x])
        dele = 0
        for x in order:
            ls = P.lines_through(x)
            if L2[ls].min() >= 2:
                L2[ls] -= 1
                Sset.discard(x)
                dele += 1
        e1 = sum(1 for e in X if np.any(L2[P.lines_through(e)] == 1))
        rest = list(Sset)
        rng.shuffle(rest)
        for x in rest:
            ls = P.lines_through(x)
            if L2[ls].min() >= 2:
                L2[ls] -= 1
                Sset.discard(x)
        e2 = sum(1 for e in X if e in Sset and np.any(L2[P.lines_through(e)] == 1))
        print('   union with smooth cubic |E|=%d: loads <= %d, |gT n E|=%d, deleted %d, ess E after T-pruning %d, '
              'in minimal set %d (%.3f q)' % (len(X), L2.max() + 0, mm, dele, e1, e2, e2 / q))
    sys.stdout.flush()


for r in [2, 3, 4, 5]:
    run(r)
