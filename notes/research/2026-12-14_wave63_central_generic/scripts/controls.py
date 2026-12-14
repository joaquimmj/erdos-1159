"""Controls for Theorem R at primes p = 13..31 (sets need not block; only <= 4 points per line):
  dispersed : random greedy 4-capped set of size about 2p
  conic     : the conic y^2 = xz (p+1 points) plus random points, <= 4 per line
  cubic     : rational points of y^2 z = x^3 + 3 x z^2 + 5 z^3 (elliptic, <= 3 per line) plus random
kappa(S) = min over sampled z in S of kappa_z.  Theorem R predicts kappa >= 2p - e - n/r for
a component of degree r carrying n points of Z_L.  Output out/controls.txt"""
import sys, os, random
from pg import plane
from kappa import kappa_z, uncovered, hilbert, min_curve_degree

def greedy_fill(PL, S, target, rnd, cap=4):
    ld = [0] * PL.N
    for X in S:
        for li in PL.through[X]: ld[li] += 1
    S = list(S); order = list(range(PL.N)); rnd.shuffle(order); Ss = set(S)
    for X in order:
        if len(S) >= target: break
        if X in Ss: continue
        if all(ld[li] < cap for li in PL.through[X]):
            S.append(X); Ss.add(X)
            for li in PL.through[X]: ld[li] += 1
    return sorted(S)

def curve_pts(PL, f):
    p = PL.p
    return [i for i, v in enumerate(PL.P) if f(*v) % p == 0]

if __name__ != "__main__":
    raise SystemExit
out = open(os.path.join(os.path.dirname(__file__), '..', 'out', 'controls_%s.txt' % '_'.join(sys.argv[1:])), 'w')
for p in [int(a) for a in sys.argv[1:]]:
    PL = plane(p)
    conic = curve_pts(PL, lambda x, y, z: y * y - x * z)
    cub = curve_pts(PL, lambda x, y, z: y * y * z - x ** 3 - 3 * x * z * z - 5 * z ** 3)
    for kind in ('dispersed', 'conic', 'cubic'):
        for rep in range(2):
            rnd = random.Random(100 * p + rep)
            base = {'dispersed': [], 'conic': conic, 'cubic': cub}[kind]
            S = greedy_fill(PL, base, 2 * p + 2, rnd)
            zs = (rnd.sample(base, 2) if base else []) + rnd.sample([x for x in S if x not in base], 2)
            best = None
            for z in zs:
                L, lb, st = kappa_z(PL, S, z, tl=float(os.environ.get("TL", "15")))
                if L is not None and (best is None or len(L) < len(best[0])):
                    best = (L, z, lb, st)
            L, z, lb, st = best; l = len(L); ZL = uncovered(PL, L)
            k = (2 * p - 2 - l) // 2
            on_c = sum(1 for X in ZL if X in set(base))
            e = min_curve_degree(PL, ZL) if l <= 2 * p - 2 else -1
            H = hilbert(PL, ZL, k) if l <= 2 * p - 2 else -1
            line = ('p=%2d %-9s rep=%d s=%d |S∩curve|=%d kappa<=%d (lb %d, %s) 2p-kappa=%d |Z_L|=%d on curve=%d e=%d H(k=%d)=%d<=|Z_L|/2:%s'
                    % (p, kind, rep, len(S), len(set(S) & set(base)), l, lb, st, 2 * p - l, len(ZL), on_c, e, k, H, H <= len(ZL) / 2))
            print(line, flush=True); out.write(line + '\n'); out.flush()
