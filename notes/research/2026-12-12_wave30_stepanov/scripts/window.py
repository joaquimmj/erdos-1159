# Two-sided degree table (Prop B): exact counting window [s_lo, s_hi] for cap C in PG(2,p), and the degrees of the
# fibre excess G (s' - p, with s' = s - w >= s - C) and fibre complement Q (C p - s', >= C p - s) at the window
# ends and centre.  Shows deg Q > p throughout the window (upper-Redei vacuity) for every C >= 4, p >= 5.
import math
def window(p, C):
    N = p * p + p + 1; b = C * (p + 1) + 1
    S = [s for s in range(1, C * p + 2) if s * s - b * s + C * N <= 0]
    return (min(S), max(S)) if S else None
bad = []
for C in range(4, 13):
    for p in [x for x in range(5, 2000) if all(x % d for d in range(2, int(x ** .5) + 1))]:
        if C >= p: continue
        w = window(p, C)
        if w is None: continue
        lo, hi = w
        if C * p - hi <= p - 3: bad.append((p, C, lo, hi))   # some n with Cp-s' < n <= p-2 exists
print('cases where the upper-Redei condition is non-vacuous (Cp - s_hi <= p-3) at the top of the window (C>=4, primes 5..2000):', bad[:10], len(bad))
for C in (4, 5, 6, 8):
    for p in (13, 101, 1009):
        lo, hi = window(p, C); mid = (lo + hi) // 2
        print('C=%d p=%d window=[%d,%d] (%.3fp,%.3fp)  degQ_min=Cp-s_hi=%d (%.3fp)  degG at centre ~ %d (%.3fp)' % (
            C, p, lo, hi, lo / p, hi / p, C * p - hi, (C * p - hi) / p, mid - p, (mid - p) / p))
from collections import defaultdict
mx = defaultdict(int)
for (p, C, lo, hi) in bad: mx[C] = max(mx[C], p)
print('largest prime with a non-vacuous upper-Redei range, per C:', dict(mx))
