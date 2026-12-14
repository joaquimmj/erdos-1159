"""Generalised Prop O in characteristic 3 on the S_A families.
T = S_A with f(x) = x^(3^e), e = 1 (Q = 3, cap 4) and e = 2 (x^9: cap 10 at q = 81, 729; cap 4 at q = 27, 243
where x^9 is not F_9-linear).  t = a point of T with the most tangents.
Cubics (smooth Weierstrass, char 3):
  SSbij : y^2 = x^3 - nu x (j = 0, supersingular, -a4 = nu a non-square), centre O = (0:1:0) (bijective)
  SSsq  : j = 0 with -a4 a square (no bijective centre), O = best a1 in a sample
  ORDk  : ordinary (a2 != 0), O = best a1 in a sample (two curves), and ORDrnd: ordinary, random O
S' = (gT - {O}) u E(F_q) u R, R = conic repair points on tangent images missing E.
Reports: k, profile of the tangent images (n1 unisecant / n0 missing / n2 / n3), |R|, cap of S', essential
E points (all / exactly one tangent) in S', then the same in minimal subsets for six deletion orders.
Usage: nice -n 19 python3 propo_char3.py R1 R2 ... > ../out/propo_char3_rR.txt"""
import random
import sys
import time

from w54 import *

rng = random.Random(5454)


def pick_curves(F):
    q = F.q
    sq = set(int(F.mul[x, x]) for x in range(1, q))
    nu = next(x for x in range(1, q) if x not in sq)
    out = [('SSbij', 0, int(F.neg[nu]), 0)]
    a4 = next(a for a in range(1, q) if int(F.neg[a]) in sq)
    out.append(('SSsq', 0, a4, 1))
    c = 0
    while c < 2:
        a2, a4, a6 = rng.randrange(1, q), rng.randrange(q), rng.randrange(q)
        if weierstrass_smooth(F, a2, a4, a6):
            out.append(('ORD%d' % c, a2, a4, a6))
            c += 1
    return out


def best_centre(P, CO, E, nsample):
    Es = set(int(e) for e in E)
    outs = [i for i in rng.sample(range(P.N), min(P.N, nsample + len(E))) if i not in Es][:nsample]
    a0, a1 = a0_all(P, CO, E, outs)
    i = int(np.argmax(a1 * 1000 - a0))
    j = rng.randrange(len(outs))
    return outs[i], outs[j]


def main(r):
    F = GF(3, r)
    q = F.q
    P0 = PlaneQ(F)
    CO = all_coords(P0)
    O_x = int(P0.index(P0.normv(np.array([(0, 1, 0)])))[0])
    for e in (1, 2):
        P, T, nu = SA_family(F, e)
        Tidx = P.index(P.normv(np.array(T, dtype=np.int64)))
        L = loads_idx(P, Tidx, CO)
        k = {int(t): int(np.sum(L[P.lines_through(tuple(CO[t]))] == 1)) for t in Tidx}
        kv = np.array(list(k.values()))
        hist = np.bincount(kv)
        top = sorted(set(kv.tolist()))[-3:]
        print('=== q=%d  T = S_A with x^(3^%d): |T|=%d loads %d..%d, load profile %s; tangent degrees min %d '
              'mean %.2f max %d; top degrees %s with multiplicities %s' % (
                  q, e, len(T), L.min(), L.max(), np.bincount(L)[1:].tolist(), kv.min(), kv.mean(), kv.max(),
                  top, [int(hist[x]) for x in top]))
        sys.stdout.flush()
        tmax = max(k, key=lambda t: k[t])
        for (name, a2, a4, a6) in pick_curves(F):
            t0 = time.time()
            E = weierstrass_points(P, CO, a2, a4, a6)
            if name == 'SSbij':
                cents = [('O=(0:1:0)', O_x)]
            else:
                b, rr = best_centre(P, CO, E, 400 if q <= 81 else 150)
                cents = [('O=best-a1', b)]
                if name == 'ORD0':
                    cents.append(('O=random', rr))
            for cname, O in cents:
                st, S, L2, propO, gTs, R, Es = prop_o_gen(P, CO, F, rng, Tidx, tmax, E, O,
                                                           trials=30 if q <= 81 else 12)
                print('  %-6s (a2,a4,a6)=(%d,%d,%d) |E|=%d %-10s a(O)=%s | k=%d images: n1=%d n0=%d n2=%d n3=%d, '
                      '|R|=%d | S\': |S|=%d loads %d..%d, |gT n E|=%d, essE=%d (exactly-1: %d) = %.3f q' % (
                          name, a2, a4, a6, len(E), cname, st['a'], st['k'], st['n1'], st['n0'], st['n2'], st['n3'],
                          st['R'], st['size'], st['minload'], st['cap'], st['gTE'], st['essE'], st['essE1'],
                          st['essE1'] / q))
                for row in prune_report(P, CO, rng, S, L2, propO, gTs, R, Es):
                    print('      prune %-11s |Smin|=%4d loads %d..%d  essE=%4d  exactly-1=%4d  PropO-pts exactly-1=%4d'
                          '  (essE/q=%.3f, ex1/q=%.3f)' % (row[0], row[1], row[3], row[2], row[4], row[5], row[6],
                                                          row[4] / q, row[5] / q))
                print('      [%.1fs]' % (time.time() - t0))
                sys.stdout.flush()


for a in sys.argv[1:]:
    main(int(a))
