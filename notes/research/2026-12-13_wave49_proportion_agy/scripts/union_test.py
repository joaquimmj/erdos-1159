"""Numerical illustration of Theorem 1 (union-averaging) and of the pruning heuristic for the
minimal version (Lemma M).  For a stored (1..C)-witness T at prime p and a smooth Hesse cubic E:
  1. pick g in PGL(3,p) (random trials) with |gT n E| <= average = |T||E(F_p)|/(p^2+p+1);
  2. S = gT u A for A = (i) all of E(F_p), (ii) a uniformly random subset of size ~ delta |E|;
     report loads (Theorem 1: <= C+3) and additive energy of S n E (random level);
  3. prune gT greedily (remove points of gT while every line keeps load >= 1) and count the
     points of A that become essential (on a 1-line) -- the only way to make A essential.
Usage: python3 union_test.py > ../out/union_test.txt"""
import random
import sys
from collections import Counter

import numpy as np

from pg import *

random.seed(4949)


def rand_g(p):
    while True:
        g = np.array([[random.randrange(p) for _ in range(3)] for _ in range(3)], dtype=np.int64)
        d = int(round(np.linalg.det(g))) % p
        if d:
            return g


def apply(g, S, p):
    return [norm(tuple(int(c) for c in (g @ np.array(s)) % p), p) for s in S]


def energy(Aidx, add):
    cnt = Counter(add[i, j] for i in Aidx for j in Aidx)
    return sum(v * v for v in cnt.values()) / len(Aidx) ** 3


def run(p, path, C, t, delta, trials=60):
    T0 = read_set(path, p)
    E = Cubic(p, lambda x, y, z: x ** 3 + y ** 3 + z ** 3 - t * x * y * z,
              lambda x, y, z: (3 * x * x - t * y * z, 3 * y * y - t * x * z, 3 * z * z - t * x * y), 't=%d' % t)
    Eset = set(E.smooth)
    avg = len(T0) * len(E.smooth) / (p * p + p + 1)
    best = None
    for _ in range(trials):
        g = rand_g(p)
        T = apply(g, T0, p)
        k = sum(1 for x in T if x in Eset)
        if best is None or k < best[0]:
            best = (k, T)
    k, T = best
    print('p=%d witness %s C=%d |T|=%d  E: Hesse t=%d |E(F_p)|=%d ; average |gT n E| = %.2f, chosen g gives %d' % (
        p, os.path.basename(path), C, len(T), t, len(E.smooth), avg, k))
    inc = incidence(p)
    add = E.group(norm((1, -1, 0), p))
    Tset = set(T)
    for label, A in [('whole E', list(E.smooth)),
                     ('random delta=%.2f' % delta, random.sample(E.smooth, int(round(delta * len(E.smooth)))))]:
        S = sorted(Tset | set(A))
        L = loads(S, p, inc)
        SE = [x for x in S if x in Eset]
        en = energy([E.idx[x] for x in SE], add)
        # greedy pruning of T-points only
        P, idx, M = inc
        cur = L.copy()
        Sset = set(S)
        order = [x for x in T if x not in set(A)]
        random.shuffle(order)
        removed = 0
        for x in order:
            col = M[:, idx[x]] == 1
            if np.all(cur[col] >= 2):
                cur[col] -= 1
                Sset.discard(x)
                removed += 1
        one = (cur == 1)
        essA = sum(1 for a in A if np.any(one & (M[:, idx[a]] == 1)))
        print('  %-18s |S|=%d loads %d..%d (C+3=%d)  |S n E|=%d (%.2f p)  energy(S n E)=%.3f (density %.3f) ;'
              ' after pruning %d T-points: loads %d..%d, essential points of A: %d/%d' % (
                  label, len(S), L.min(), L.max(), C + 3, len(SE), len(SE) / p, en, len(SE) / len(E.smooth),
                  removed, cur.min(), cur.max(), essA, len(A)))


if __name__ == '__main__':
    SW = os.path.join(REPO, 'notes/research/2026-12-11_sweep_p41_151/witnesses')
    run(13, os.path.join(REPO, 'results/q13_cap5.txt'), 5, 2, 0.5)
    run(103, os.path.join(SW, 'p103_K7.txt'), 7, 84, 0.385)
    run(73, os.path.join(SW, 'p73_K7.txt'), 7, 5, 0.5)
