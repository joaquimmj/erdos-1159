"""Tangent-degree census on the stored prime witnesses (../out/inventory.txt) and on a minimal
subset of each (random-order pruning).  k_t = number of 1-lines (tangents) through t in S.
Also: load profile, f2 = n_2 / C(|S|,2) (density of the 2-secant graph), and greedy free sets:
  I is K-free if every t in I has 1 <= k_t <= K and no line L with |L n S| >= 2 has L n S inside I.
(Prop F of the memo: a K-free set of size beta*p gives Theta(p) essential points on a cubic.)
Usage: python3 census.py > ../out/census.txt"""
import random
import sys

from pgs import *

rng = random.Random(5252)


def prune_min(pl, S, L, order):
    L = L.copy()
    keep = set(S)
    for t in order:
        ls = pl.lines_through(t)
        if L[ls].min() >= 2:
            L[ls] -= 1
            keep.discard(t)
    return sorted(keep), L


def free_set(pl, S, L, k, K, order):
    cnt = {}
    I = []
    for i in order:
        if not (1 <= k[i] <= K):
            continue
        ls = pl.lines_through(S[i])
        bad = False
        for l in ls[L[ls] >= 2]:
            if cnt.get(int(l), 0) == L[l] - 1:
                bad = True
                break
        if bad:
            continue
        I.append(i)
        for l in ls[L[ls] >= 2]:
            cnt[int(l)] = cnt.get(int(l), 0) + 1
    return I


def stats(pl, S, L=None):
    k, L = pl.tangent_degrees(S, L)
    return k, L


if __name__ == '__main__':
    print('# p C |S| | min k: mean med max frac<=3 frac<=6 tau/p | prof n1..nC (/N) f2 | free3(rand,asc) free6(asc) | '
          'MINIMAL: |M| mean med max frac<=3 tau/p kmax/p free3(asc)')
    for line in open(os.path.join(HERE, '..', 'out', 'inventory.txt')):
        p, C, s, f = line.split()
        p, C = int(p), int(C)
        if C > 9:
            continue
        pl = Plane(p)
        S = read_set(os.path.join(REPO, f), p)
        k, L = stats(pl, S)
        prof = np.bincount(L, minlength=C + 1)[1:C + 1] / pl.N
        n2 = np.sum(L == 2)
        f2 = n2 / (len(S) * (len(S) - 1) / 2)
        order = list(range(len(S)))
        rng.shuffle(order)
        fr3 = len(free_set(pl, S, L, k, 3, order))
        asc = sorted(range(len(S)), key=lambda i: (k[i], rng.random()))
        fa3 = len(free_set(pl, S, L, k, 3, asc))
        fa6 = len(free_set(pl, S, L, k, 6, asc))
        o2 = list(S)
        rng.shuffle(o2)
        M, LM = prune_min(pl, S, L, o2)
        km, LM = stats(pl, M, LM)
        ascm = sorted(range(len(M)), key=lambda i: (km[i], rng.random()))
        fm3 = len(free_set(pl, M, LM, km, 3, ascm))
        print('%4d %d %5d | %d %.2f %d %d %.3f %.3f %.2f | %s %.3f | %d %d %d | %5d %.2f %d %d %.3f %.2f %.3f %d  %s' % (
            p, C, len(S), k.min(), k.mean(), np.median(k), k.max(), np.mean(k <= 3), np.mean(k <= 6), k.sum() / p,
            ' '.join('%.3f' % x for x in prof), f2, fr3, fa3, fa6,
            len(M), km.mean(), np.median(km), km.max(), np.mean(km <= 3), km.sum() / p, km.max() / p, fm3,
            os.path.basename(f)))
        sys.stdout.flush()
