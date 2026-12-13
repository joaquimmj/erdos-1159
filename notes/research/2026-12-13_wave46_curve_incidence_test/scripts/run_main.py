"""Main experiment: richest conic / cubic / quartic on every stored prime witness and on
equal-size controls (uniform random; random greedy with the same cap C).
Writes out/main.jsonl (one JSON object per set and degree)."""
import json
import math
import os
import sys
import time
import numpy as np
from common import *

OUT = os.path.join(HERE, '..', 'out', 'main.jsonl')
W16 = os.path.join(REPO, 'notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit')
SW = os.path.join(REPO, 'notes/research/2026-12-11_sweep_p41_151/witnesses')
KC = os.path.join(REPO, 'notes/research/2026-12-12_wave24_kcensus/witnesses')

CONIC_WORK = 2.0e8     # pencils * s
CUBIC_WORK = 5.0e7
QUART_WORK = 1.0e7


def witnesses():
    L = [(11, os.path.join(REPO, 'results/q11_cap4.txt'), 'LS/SAT'),
         (13, os.path.join(REPO, 'results/q13_cap5.txt'), 'LS/SAT')]
    for p, s in [(11, 21), (11, 33), (13, 21), (13, 30), (13, 45), (17, 33), (17, 43), (17, 53),
                 (19, 33), (19, 45), (19, 56), (23, 53), (23, 61), (23, 69), (29, 78), (31, 75),
                 (31, 77), (37, 77), (37, 93), (43, 101)]:
        L.append((p, os.path.join(W16, 'PG2_%d_cap5_s%d_1.txt' % (p, s)), 'W16'))
    L.append((41, os.path.join(SW, 'p41_K5.txt'), 'group(tetra)'))
    for p in [59, 71, 73, 83, 89, 97, 101, 103, 107, 109, 113, 137, 139]:
        L.append((p, os.path.join(SW, 'p%d_K7.txt' % p), 'group'))
    for p in [151, 157, 167, 179, 181, 193]:
        L.append((p, os.path.join(KC, 'p%d_K8_kr_3.txt' % p), 'K_r torus'))
    return L


def conic_run(F, S, seed):
    s = len(S)
    if math.comb(s, 4) * s <= 3.0e8:
        r = run_cm(F, S, 2, 0, 0, seed)
        r['cert'] = None       # exact over irreducible conics with >= 5 points
        r['exact'] = True
        return r
    target = CONIC_WORK / s
    g = 2
    while g * math.comb(s // g, 4) > target:
        g += 1
    r = run_cm(F, S, 2, 1, g, seed)
    r['cert'] = 3 * g + 1      # no irreducible conic with >= cert points
    r['exact'] = False
    return r


def analyse(tag, kind, F, S, C, seed, out):
    s = len(S)
    q = F.q
    loads = line_loads(F, S)
    rec0 = dict(tag=tag, kind=kind, q=q, s=s, C=C, minload=int(loads.min()), maxload=int(loads.max()))
    t = time.time()
    r = conic_run(F, S, seed)
    out.write(json.dumps(dict(rec0, d=2, maxany=r['maxany'], maxstar=r['maxstar'], exact=r['exact'], cert=r['cert'],
                              pencils=r['pencils'], fm=first_moment_max(q, s, 2), sec=round(time.time() - t, 1),
                              curve=r['curve'])) + '\n')
    t = time.time()
    if math.comb(s, 8) * s <= 5.0e7:
        r = run_cm(F, S, 3, 0, 0, seed); det = 9; ex = True
    else:
        T = int(CUBIC_WORK / s); r = run_cm(F, S, 3, 2, T, seed); det = detect_m(s, 8, T); ex = False
    out.write(json.dumps(dict(rec0, d=3, maxany=r['maxany'], maxstar=r['maxstar'], exact=ex, det95=det,
                              pencils=r['pencils'], fm=first_moment_max(q, s, 3), sec=round(time.time() - t, 1),
                              curve=r['curve'])) + '\n')
    if s <= 70 and q <= 23:
        t = time.time()
        T = int(QUART_WORK / s)
        r = run_cm(F, S, 4, 2, T, seed)
        out.write(json.dumps(dict(rec0, d=4, maxany=r['maxany'], maxstar=r['maxstar'], exact=False,
                                  det95=detect_m(s, 13, T), pencils=r['pencils'], fm=first_moment_max(q, s, 4),
                                  sec=round(time.time() - t, 1), curve=r['curve'])) + '\n')
    out.flush()


def main():
    rng = np.random.default_rng(46)
    only = set(map(int, sys.argv[1:])) if len(sys.argv) > 1 else None
    with open(OUT, 'a') as out:
        for p, path, src in witnesses():
            if only and p not in only:
                continue
            F = GF(p)
            S = read_set(F, path)
            C = int(line_loads(F, S).max())
            tag = '%s' % os.path.basename(path)
            analyse(tag, 'witness:' + src, F, S, C, 1, out)
            nu = 2 if p <= 13 else 1
            for i in range(nu):
                analyse(tag, 'uniform', F, random_set(F, len(S), rng), C, 2 + i, out)
            if p < 150:
                X = capped_random_set(F, len(S), C, rng)
                if X is not None:
                    analyse(tag, 'capped', F, X, C, 9, out)
                else:
                    out.write(json.dumps(dict(tag=tag, kind='capped', q=p, s=len(S), C=C, fail=True)) + '\n')
            print(p, tag, 'done', flush=True)


if __name__ == '__main__':
    main()
