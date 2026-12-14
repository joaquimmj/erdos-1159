"""Check of Prop F (memo section 4) on witnesses with large 3-free sets: take a 3-free set I (greedy,
ascending tangent degree), a random g and a random smooth cubic E; delete SIMULTANEOUSLY all t in I with
gt not on E and all tangent lines of gt meeting E(F_p) (no greedy repair); verify that the result is a
(1..C+3)-set and count essential E-points (distinct).  Prop F predicts a blocking set and, in
expectation, at least about |I|/8 good points (rigorous bound (1/2 - o(1))^k per point, k <= 3).
Usage: python3 prop_f.py > ../out/prop_f.txt"""
import random
import sys

from pgs import *
from census import free_set

rng = random.Random(6161)
print('# p C |T| |I| (3-free) | trials: good points, blocking?, loads, essential E-points (mean over 5 g)')
for line in open(os.path.join(HERE, '..', 'out', 'inventory.txt')):
    p, C, s, f = line.split()
    p, C = int(p), int(C)
    if C > 9 or p < 40 or p > 400:
        continue
    pl = Plane(p)
    T = read_set(os.path.join(REPO, f), p)
    k, L = pl.tangent_degrees(T)
    asc = sorted(range(len(T)), key=lambda i: (k[i], rng.random()))
    I = free_set(pl, T, L, k, 3, asc)
    if len(I) < 0.2 * p:
        continue
    goods, esss, oks = [], [], []
    for _ in range(5):
        ab, E = random_smooth_cubic(p, rng)
        Es = set(E)
        LE = pl.loads(E)
        g = rand_g(p, rng)
        gT = apply(g, T, p)
        LgT = pl.loads(gT)
        D = []
        for i in I:
            x = gT[i]
            if x in Es:
                continue
            ls = pl.lines_through(x)
            tl = ls[LgT[ls] == 1]
            if np.all(LE[tl] >= 1):
                D.append(x)
        S = (set(gT) - set(D)) | Es
        L2 = pl.loads(sorted(S))
        ok = (L2.min() >= 1)
        ess = sum(1 for e in E if np.any(L2[pl.lines_through(e)] == 1))
        goods.append(len(D)); esss.append(ess); oks.append(ok and L2.max() <= C + 3)
    print('%4d %d %5d |I|=%4d | good %.1f (|I|/8 = %.1f) | all blocking & cap<=C+3: %s | ess E %.1f (%.3f p)  %s' % (
        p, C, len(T), len(I), np.mean(goods), len(I) / 8, all(oks), np.mean(esss), np.mean(esss) / p, os.path.basename(f)))
    sys.stdout.flush()
