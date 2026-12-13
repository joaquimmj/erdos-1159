"""Lemma P bookkeeping: list all window profiles with Vsum <= vmax, their Lemma-P partner
(sigma=0, a4=0) <-> (sigma=1, a1=0), and whether the partner lies in the moment window.
usage: python3 pairing.py q vmax"""
import sys
from fractions import Fraction
from profiles import profiles, window
q, vmax = int(sys.argv[1]), Fraction(sys.argv[2])
pr, (lo, hi) = profiles(q)
print('# q=%d window=[%d,%d]' % (q, lo, hi))
for d in pr:
    if d['Vsum'] > vmax:
        break
    s, a, sg = d['s'], d['a'], d['sigma']
    if sg == 0 and a[3] == 0:
        pa, ps, psg = (0, a[0], a[1], a[2]), s + 1, 1
    elif sg == 1 and a[0] == 0:
        pa, ps, psg = (a[1], a[2], a[3], 0), s - 1, 0
    else:
        pa = None
    if pa:
        inw = lo <= ps <= hi
        print(sg, a, 's=%d' % s, 'V=%s' % d['Vsum'], '<-> %d %s s=%d %s' % (psg, pa, ps, 'in window' if inw else 'OUTSIDE window => excluded'))
    else:
        print(sg, a, 's=%d' % s, 'V=%s' % d['Vsum'], 'unpaired')
