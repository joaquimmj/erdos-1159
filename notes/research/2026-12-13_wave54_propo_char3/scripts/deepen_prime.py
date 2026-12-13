"""Deepen (B): prime-side test of Prop O_gen on the tangent-heavy stored prime witnesses
(p >= 100, k_max >= 0.1p; list from the wave-54 tangent census, out/census_ilp.tsv, read-only).

For each witness T and its point t of maximal tangent degree k:
  route 'bij'  : p = 2 mod 3 only.  Smooth j = 0 curve y^2 = x^3 + b (x -> x^3 bijective), centre
                 (0:1:0) is bijective (a0 = 0, a1 = p+1); Prop O_gen (a), cost +3.
  route 'a0<=3': best a1 among sampled centres O with a0(O) <= 3 on NCURVE random smooth curves
                 y^2 = x^3 + a x + b (b != 0, a != 0, i.e. j != 0, 1728 avoided except by chance).
                 We record min a0 seen; Chebotarev predicts a0 ~ (p+1)/3 for S3 monodromy.
  route 'rep'  : conic repair (Prop O_gen (b)) at the best-a1 centre overall, cost <= +5.
For each run: S' cap, ex1 (E-points with exactly one tangent) in S', and over 3 deletion orders the
minimal-set cap, essential E-points, exactly-one E-points.
Usage (from scripts/): nice -n 19 python3 deepen_prime.py > ../out/deepen_prime.txt"""
import os
import random
import re
import sys
import time

from w54 import *
from propo_general import smooth_ab

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
CENSUS = os.path.join(HERE, '..', '..', '2026-12-13_wave54_tangent_census', 'out', 'census_ilp.tsv')
NCURVE = int(os.environ.get('NCURVE', '3'))
NSAMP = int(os.environ.get('NSAMP', '600'))
rng = random.Random(5454)


def read(path, P):
    S = set()
    for line in open(path):
        if line.lstrip().startswith('#'):
            continue
        t = [x for x in re.split(r'[\s,;()]+', line.strip()) if x]
        if len(t) >= 3:
            try:
                S.add(P.norm(tuple(int(c) % P.q for c in t[:3])))
            except ValueError:
                pass
    return sorted(S)


def runs(P, CO, F, Tidx, tmax, E, O, C, tag, p):
    st, S, L2, propO, gTs, R, Es2 = prop_o_gen(P, CO, F, rng, Tidx, tmax, E, O, trials=12)
    rows = prune_report(P, CO, rng, S, L2, propO, gTs, R, Es2, orders=('rand', 'E_first', 'nonE_first'))
    print('  %-6s a(O)=%s n1=%d n0=%d |R|=%d | S\' cap %d (C+%d) ex1=%d (%.3fp) | minimal: %s' % (
        tag, st['a'], st['n1'], st['n0'], st['R'], st['cap'], st['cap'] - C, st['essE1'], st['essE1'] / p,
        '; '.join('%s cap %d ess %d ex1 %d (%.2fp)' % (r[0], r[2], r[4], r[5], r[5] / p) for r in rows)))
    sys.stdout.flush()
    return st, rows


rows_in = []
for line in open(CENSUS):
    if line.startswith('#'):
        continue
    f = line.rstrip('\n').split('\t')
    p, C, s, Tmax, Mmax, path = int(f[0]), int(f[1]), int(f[2]), int(f[10]), int(f[21]), f[36]
    if p >= 100 and max(Tmax, Mmax) >= 0.1 * p:
        rows_in.append((p, C, s, Tmax, path))
only = [int(x) for x in sys.argv[1:]]
for p, C, s, Tmax, path in rows_in:
    if only and p not in only:
        continue
    t0 = time.time()
    F = GF(p, 1)
    P = PlaneQ(F)
    CO = all_coords(P)
    T = read(os.path.join(REPO, path), P)
    Tidx = P.index(P.normv(np.array(T, dtype=np.int64)))
    L = loads_idx(P, Tidx, CO)
    assert L.min() >= 1 and L.max() == C, (L.min(), L.max())
    k = {int(t): int(np.sum(L[P.lines_through(tuple(CO[t]))] == 1)) for t in Tidx}
    tmax = max(k, key=lambda t: k[t])
    print('p=%d (p mod 3 = %d) C=%d |T|=%d k_max=%d (%.3fp)  %s' % (p, p % 3, C, len(T), k[tmax], k[tmax] / p,
                                                                   os.path.basename(path)))
    if p % 3 == 2:
        b = rng.randrange(1, p)
        E = weierstrass_points(P, CO, 0, 0, b)
        O = P.index(P.normv(np.array([(0, 1, 0)])))[0]
        runs(P, CO, F, Tidx, tmax, E, int(O), C, 'bij', p)
    best_small, best_any, mina0 = None, None, 10 ** 9
    for c in range(NCURVE):
        while True:
            a, b = rng.randrange(1, p), rng.randrange(1, p)
            if smooth_ab(F, a, b):
                break
        E = weierstrass_points(P, CO, 0, a, b)
        Es = set(int(e) for e in E)
        outs = [i for i in rng.sample(range(P.N), NSAMP + 50) if i not in Es][:NSAMP]
        a0, a1 = a0_all(P, CO, E, outs)
        mina0 = min(mina0, int(a0.min()))
        i = int(np.argmax(a1 * 1000 - a0))
        if best_any is None or a1[i] > best_any[0]:
            best_any = (int(a1[i]), int(a0[i]), E, outs[i], (a, b))
        ok = np.where(a0 <= 3)[0]
        if len(ok):
            j = ok[int(np.argmax(a1[ok]))]
            if best_small is None or a1[j] > best_small[0]:
                best_small = (int(a1[j]), int(a0[j]), E, outs[j], (a, b))
    print('  centre search: %d curves x %d centres; min a0 = %d (Chebotarev ~ (p+1)/3 = %.0f); '
          'centres with a0<=3: %s; best a1 overall %d (a0 %d)' % (
              NCURVE, NSAMP, mina0, (p + 1) / 3, 'none' if best_small is None else 'a1=%d' % best_small[0],
              best_any[0], best_any[1]))
    if best_small is not None:
        runs(P, CO, F, Tidx, tmax, best_small[2], best_small[3], C, 'a0<=3', p)
    runs(P, CO, F, Tidx, tmax, best_any[2], best_any[3], C, 'rep', p)
    print('  [%.0fs]' % (time.time() - t0))
    sys.stdout.flush()
