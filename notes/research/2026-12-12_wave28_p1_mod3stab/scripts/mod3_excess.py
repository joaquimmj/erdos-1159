"""Check two identities on point sets of PG(2,p), p prime.

(I1) mod-3 excess identity (any plane of order q, any point set S with |S| = s):
     E(S) := #{L : y_L != 1 mod 3}
     f(s) := -(1/2) * sum_L (y_L - 1)(y_L - 4) = -(1/2)(s(q+s) - 5 s(q+1) + 4N)   [depends on s only]
     E(S) - f(s) = sum_L g(y_L),  g(y) = [y != 1 mod 3] + (y-1)(y-4)/2,
     g = 0 on {1,2,3,4}, g(0)=3, g(5)=3, g(6)=6, g(7)=9, g(8)=15, ...
(I2) Redei first-order discriminant count, closed form: for blocking S, P0 in S,
     sum_{L not through P0} (y_L - 2)_+ = p(d - p) + t1'(P0),  d = s - p - 1,
     t1'(P0) = number of tangent lines (load 1) not through P0.
Usage: python3 mod3_excess.py FILE...
"""
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plane import read_points, loads, dedup
from load_patterns import guess_p


def g(y):
    return ((y % 3) != 1).astype(np.int64) + ((y - 1) * (y - 4)) // 2


def main(files):
    print('file\tp\ts\tE\tf(s)\tE-f\tsum_g\tI1_ok\tI2_ok\thist')
    for fpath in files:
        pts = read_points(fpath)
        if not pts:
            continue
        p = guess_p(fpath, pts)
        pts = dedup(pts, p)
        s = len(pts)
        y, inc = loads(pts, p)
        N = p * p + p + 1
        E = int(np.sum(y % 3 != 1))
        twof = -(s * (p + s) - 5 * s * (p + 1) + 4 * N)
        assert twof == -int(np.sum((y - 1) * (y - 4)))
        sg = int(np.sum(g(y)))
        ok1 = (2 * E - twof) == 2 * sg
        ok2 = True
        if y.min() >= 1:
            d = s - p - 1
            T = int(np.sum(np.clip(y - 2, 0, None)))
            t1 = int(np.sum(y == 1))
            for li in inc:
                lhs = T - int(np.sum(np.clip(y[li] - 2, 0, None)))
                t1p = t1 - int(np.sum(y[li] == 1))
                if lhs != p * (d - p) + t1p:
                    ok2 = False
        hist = np.bincount(y)
        print('%s\t%d\t%d\t%d\t%.1f\t%.1f\t%d\t%s\t%s\t%s' % (fpath.split('/')[-1], p, s, E, twof / 2,
              E - twof / 2, sg, ok1, ok2 if y.min() >= 1 else 'n/a', [int(v) for v in hist]))


if __name__ == '__main__':
    main(sys.argv[1:])
