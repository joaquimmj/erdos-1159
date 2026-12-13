"""Characteristic 2: the cap-6 family S_B (three graphs y = c_i x^2, c1+c2+c3 = 0, plus (0:1:0)) has
almost no tangents.  Union with the smooth Fermat cubic (q = 2^odd = 2 mod 3, smooth in char 2) and
prune to a minimal set; count essential Fermat points.  Two pruning orders:
  'T-first'  : delete points of gT greedily (random order), then the rest;
  'random'   : one random order over all points.
Usage: python3 sb_scaling.py > ../out/sb_scaling.txt"""
import random
import sys

from gfq import *
from prop_o_q import SB

rng = random.Random(2222)


def fermat(F, P):
    idx = np.arange(P.N)
    pts = np.array([P.unindex(i) for i in idx], dtype=np.int64)
    m, a = F.mul, F.add
    c = [m[m[pts[:, i], pts[:, i]], pts[:, i]] for i in range(3)]
    z = a[a[c[0], c[1]], c[2]]
    return [tuple(int(v) for v in pts[i]) for i in np.where(z == 0)[0]]


def rand_g(P):
    q = P.q
    while True:
        g = [[rng.randrange(q) for _ in range(3)] for _ in range(3)]
        if P.det(g):
            return g


def prune(P, S, order):
    L = P.loads(sorted(S))
    Sset = set(S)
    for x in order:
        ls = P.lines_through(x)
        if L[ls].min() >= 2:
            L[ls] -= 1
            Sset.discard(x)
    return Sset, L


for r in [3, 5, 7, 9]:
    F = GF(2, r)
    q = F.q
    P, T = SB(F)
    E = fermat(F, P)
    Es = set(E)
    LT = P.loads(T)
    for rep in range(2):
        g = rand_g(P)
        gT = P.apply(g, T)
        S = set(gT) | Es
        res = []
        for mode in ['T-first', 'random']:
            if mode == 'T-first':
                o1 = [x for x in gT if x not in Es]
                rng.shuffle(o1)
                o2 = list(Es)
                rng.shuffle(o2)
                order = o1 + o2
            else:
                order = list(S)
                rng.shuffle(order)
            Sset, L = prune(P, S, order)
            ess = sum(1 for e in E if e in Sset and np.any(L[P.lines_through(e)] == 1))
            res.append('%s: |Smin|=%d loads %d..%d ess E=%d (%.3f q)' % (mode, len(Sset), L.min(), L.max(), ess, ess / q))
        print('q=%4d |S_B|=%d (tangent lines of S_B: %d) |E|=%d |gT n E|=%d | %s' % (
            q, len(T), int(np.sum(LT == 1)), len(E), len(set(gT) & Es), ' | '.join(res)))
        sys.stdout.flush()
