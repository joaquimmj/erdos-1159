"""Enumerate pencil profiles at a point O of a (1..C)-set of a plane of order q.

A profile is (sigma, a) with sigma = [O in S] and a = (a_1..a_C), a_k = number of lines
through O of load k.  Then s = |S| = sum_k k a_k - q*sigma, and the pencil variance is
  V = sum_k k^2 a_k/(q+1) - (sum_k k a_k/(q+1))^2,   W = (q+1)^2 V  (an integer).
Only profiles with s in the moment window of a (1..C)-set are kept
(sum_L (n_L-1)(n_L-C) <= 0, i.e. s^2 - (C+1+q... ) see window()).
"""
import itertools
import math
from fractions import Fraction


def window(q, C):
    # sum_L (n-1)(n-C) <= 0 with sum n = s(q+1), sum n(n-1) = s(s-1), N = q^2+q+1 lines
    # => s(s-1) - C s (q+1) + C N <= 0  (sum n^2 - (1+C) sum n + C N <= 0)
    N = q * q + q + 1
    lo = [s for s in range(1, N + 1) if s * (s - 1) - C * s * (q + 1) + C * N + 0 <= 0]
    # recompute exactly: sum n^2 = s(s-1) + s(q+1)
    lo = [s for s in range(1, N + 1)
          if (s * (s - 1) + s * (q + 1)) - (1 + C) * s * (q + 1) + C * N <= 0]
    return min(lo), max(lo)


def profiles(q, C=4):
    slo, shi = window(q, C)
    out = []
    for sigma in (0, 1):
        for a in itertools.product(range(q + 2), repeat=C):
            if sum(a) != q + 1:
                continue
            S1 = sum((k + 1) * a[k] for k in range(C))
            S2 = sum((k + 1) ** 2 * a[k] for k in range(C))
            s = S1 - q * sigma
            if not (slo <= s <= shi):
                continue
            W = (q + 1) * S2 - S1 * S1
            V = Fraction(W, (q + 1) ** 2)
            out.append(dict(sigma=sigma, a=a, s=s, W=W, V=V, Vsum=Fraction(W, q + 1)))
    out.sort(key=lambda d: (d['W'], d['sigma'], d['a']))
    return out, (slo, shi)


if __name__ == '__main__':
    import sys
    q = int(sys.argv[1]); vmax = float(sys.argv[2]) if len(sys.argv) > 2 else 4
    pr, w = profiles(q)
    print('q', q, 'window', w, 'nprofiles', len(pr))
    for d in pr:
        if d['Vsum'] <= vmax:
            print(d['sigma'], d['a'], 's=%d' % d['s'], 'Vsum=%s (%.3f)' % (d['Vsum'], float(d['Vsum'])))
