#!/usr/bin/env python3
"""Width t = 3, C = 7: at mu = 3 (the only feasible mu of the outer LP of deepen_lp_small_width.py on the 0.01 grid),
minimise m_1 (usage: python3 deepen_lp_residual.py [J]) = sum beta_c^2 / mu over the outer LP, and scan a finer mu grid around 3.
If min m_1 = 1, every near-feasible configuration has all curves (almost) whole: the residual case of Theorem F."""
import sys
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, '.')
import deepen_lp_small_width as D

t, C, K = 3, 7, 8
J = int(sys.argv[1]) if len(sys.argv) > 1 else 6   # moments used (5 or 6)
print('moments j <= %d' % J)
for mu in (2.999, 2.9999, 3.0, 3.0001, 3.001):
    print('mu=%.4f outer feasible: %s' % (mu, D.feasible(t, C, mu, 'outer', None, K, J)))
# minimise m_1 at mu = 3: rebuild with an objective by wrapping linprog
orig = D.linprog
def lp_min_m1(c, **kw):
    c = np.zeros(len(c)); c[C] = 1.0   # variable m_1 sits right after the C law variables
    return orig(c, **kw)
D.linprog = lp_min_m1
ok = D.feasible(t, C, 3.0, 'outer', None, K, J)
x = D.feasible.last.x
print('mu=3: min m_1 = %.6f ; law on {1..7} = %s ; m = %s' % (x[C], np.round(x[:C], 6), np.round(x[C:], 6)))
