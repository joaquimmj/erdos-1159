"""Prop O' (conic repair) on stored prime witnesses with p = 1 mod 3 (where no smooth cubic has a bijective
centre), smooth Weierstrass cubic y^2 = x^3 + a x + b, centre O = best a1 in a sample of 300 outside points,
best of 20 random g.  Reads the wave-52 inventory (read-only).
Usage: nice -n 19 python3 prime_test.py > ../out/prime_test.txt"""
import os
import random
import re
import sys

from w54 import *
from propo_general import smooth_ab  # noqa (module runs nothing on import? see guard below)

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
INV = os.path.join(HERE, '..', '..', '2026-12-13_wave52_bounded_tangent_lemma', 'out', 'inventory.txt')
rng = random.Random(1313)


def read(path, P):
    S = set()
    for line in open(path):
        if line.lstrip().startswith('#'):
            continue
        t = [x for x in re.split(r'[\s,;()]+', line.strip()) if x]
        if len(t) >= 3:
            S.add(P.norm(tuple(int(c) % P.q for c in t[:3])))
    return sorted(S)


seen = set()
for line in open(INV):
    p, C, s, rel = line.split()
    p, C = int(p), int(C)
    if p % 3 != 1 or p > 200 or p < 13 or (p, s) in seen:
        continue
    seen.add((p, s))
    F = GF(p, 1)
    P = PlaneQ(F)
    CO = all_coords(P)
    T = read(os.path.join(REPO, rel), P)
    Tidx = P.index(P.normv(np.array(T, dtype=np.int64)))
    L = loads_idx(P, Tidx, CO)
    assert L.min() >= 1 and L.max() == C
    k = {int(t): int(np.sum(L[P.lines_through(tuple(CO[t]))] == 1)) for t in Tidx}
    tmax = max(k, key=lambda t: k[t])
    if k[tmax] == 0:
        print('p=%3d C=%d |T|=%4d: no tangents at all (k_max = 0), Prop O vacuous' % (p, C, len(T)))
        continue
    while True:
        a, b = rng.randrange(p), rng.randrange(p)
        if smooth_ab(F, a, b):
            break
    E = weierstrass_points(P, CO, 0, a, b)
    Es = set(int(e) for e in E)
    outs = [i for i in rng.sample(range(P.N), min(P.N, 360)) if i not in Es][:300]
    a0, a1 = a0_all(P, CO, E, outs)
    O = outs[int(np.argmax(a1 * 1000 - a0))]
    st, S, L2, propO, gTs, R, Es2 = prop_o_gen(P, CO, F, rng, Tidx, tmax, E, O, trials=20)
    rows = prune_report(P, CO, rng, S, L2, propO, gTs, R, Es2, orders=('rand', 'E_first', 'nonE_first'))
    print('p=%3d C=%d |T|=%4d k_max=%3d | |E|=%3d a(O)=%s n1=%d n0=%d |R|=%d S\' cap %d (C+%d) essE=%d ex1=%d (%.2fp)'
          ' | minimal: %s' % (p, C, len(T), st['k'], len(E), st['a'], st['n1'], st['n0'], st['R'], st['cap'],
                              st['cap'] - C, st['essE'], st['essE1'], st['essE1'] / p,
                              '; '.join('%s cap %d ess %d ex1 %d' % (r[0], r[2], r[4], r[5]) for r in rows)))
    sys.stdout.flush()
