"""Run the counting relaxations (aggregate2.py: LP and per-line ILP) on all profiles with V_O <= vmax."""
import sys
from fractions import Fraction
from profiles import profiles
from aggregate2 import solve
q, vmax = int(sys.argv[1]), Fraction(sys.argv[2])
pr, w = profiles(q)
print('# q=%d window=%s' % (q, w))
for d in pr:
    if d['Vsum'] > vmax: break
    lp = solve(q, d['sigma'], d['a'], integral=False)[0]
    ilp = solve(q, d['sigma'], d['a'], integral=True, tl=60)[0] if lp == 'feasible' else '-'
    print(d['sigma'], d['a'], 's=%d' % d['s'], 'Vsum=%s' % d['Vsum'], 'LP=%s ILP=%s' % (lp, ilp), flush=True)
