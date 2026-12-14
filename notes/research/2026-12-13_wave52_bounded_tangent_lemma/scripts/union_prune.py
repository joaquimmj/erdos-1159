"""Union + pruning test (the W49 pruning heuristic) on every stored witness, any p.
For a witness T (a (1..C)-set) and a random smooth Weierstrass cubic E:
  g = best of 30 random projectivities (min |gT n E|);  S = gT u E(F_p)  (a (1..C+3)-set);
  prune gT greedily (order: ascending k_t in T, ties random), keeping every line at load >= 1;
  count essential E-points (on a 1-line) -> ess1;  then prune the whole set to a minimal set
  (non-essential points only; essential points stay essential) -> ess2, and the tangent degrees
  of the essential E-points in the minimal set.
Output: p C |T| |E| deleted ess1 ess2 ess2/p  mean/max tangent degree of essential E-points, file.
Usage: python3 union_prune.py [maxp] > ../out/union_prune.txt"""
import random
import sys

from pgs import *

rng = random.Random(52052)
MAXP = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 9


def run(p, T, C, tag, reps=1):
    pl = Plane(p)
    LT = pl.loads(T)
    kT = {t: int(np.sum(LT[pl.lines_through(t)] == 1)) for t in T}
    res = []
    for _ in range(reps):
        ab, E = random_smooth_cubic(p, rng)
        Es = set(E)
        best = None
        for _ in range(30):
            g = rand_g(p, rng)
            gT = apply(g, T, p)
            m = sum(1 for x in gT if x in Es)
            if best is None or m < best[0]:
                best = (m, g, gT)
        m, g, gT = best
        kg = {gT[i]: kT[T[i]] for i in range(len(T))}
        S = sorted(set(gT) | Es)
        L = pl.loads(S)
        assert L.min() >= 1 and L.max() <= C + 3
        Sset = set(S)
        order = [x for x in gT if x not in Es]
        rng.shuffle(order)
        order.sort(key=lambda x: kg[x])
        dele = 0
        for x in order:
            ls = pl.lines_through(x)
            if L[ls].min() >= 2:
                L[ls] -= 1
                Sset.discard(x)
                dele += 1
        ess1 = sum(1 for e in E if np.any(L[pl.lines_through(e)] == 1))
        rest = list(Sset)
        rng.shuffle(rest)
        for x in rest:
            ls = pl.lines_through(x)
            if L[ls].min() >= 2:
                L[ls] -= 1
                Sset.discard(x)
        kE = [int(np.sum(L[pl.lines_through(e)] == 1)) for e in E if e in Sset]
        kE = [k for k in kE if k > 0]
        ess2 = len(kE)
        res.append((len(E), dele, ess1, ess2, np.mean(kE) if kE else 0, max(kE) if kE else 0, len(Sset)))
    return res


print('# p C |T| |E| deleted ess1 ess2 ess2/p meanK maxK |Smin| file')
for line in open(os.path.join(HERE, '..', 'out', 'inventory.txt')):
    p, C, s, f = line.split()
    p, C = int(p), int(C)
    if C > 9 or p > MAXP or p < 11:
        continue
    T = read_set(os.path.join(REPO, f), p)
    for (nE, dele, e1, e2, mk, xk, sm) in run(p, T, C, f):
        print('%4d %d %5d %4d %4d %4d %4d %.3f %5.2f %3d %5d %s' % (p, C, len(T), nE, dele, e1, e2, e2 / p, mk, xk, sm,
                                                                 os.path.basename(f)))
        sys.stdout.flush()
