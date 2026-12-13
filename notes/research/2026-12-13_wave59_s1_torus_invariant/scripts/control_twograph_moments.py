#!/usr/bin/env python3
"""Control: generic-line factorial moments of S = {y = x^3} u {y = -x^3} (two K_3 = H_{1,3} orbits).

At q = 3^r (r odd) this is the cap-4 two-graph family (plus one ideal point); there t = 3 = char,
the trinomial a^3 - A a - B is additive and the line meets each curve in 0, 1 or 3 points.
At primes p > 3 the same pair of curves has S_3 x S_3 monodromy.  We print, over generic lines
y = alpha x + beta (alpha beta != 0), M_j = E[(load)_j] for j = 1..6 and the Theorem-B prediction:
  j <= t = 3:  M_j ~ mu^j;   j = 4..5: model sum over curve sequences with each curve used <= 3 times.
Usage: python3 control_twograph_moments.py q   (q = 27, 243, or a prime)
"""
import sys, itertools
from math import comb
sys.path.insert(0, '.')
from torus_mincap import make_field

q = int(sys.argv[1])
p, add, mul, neg = make_field(q)
cube = [mul(mul(x, x), x) for x in range(q)]
S = set()
for x in range(1, q):
    S.add((x, cube[x])); S.add((x, neg(cube[x])))
S = sorted(S)
load = {}
for (x, y) in S:
    for a in range(1, q):
        b = add(y, neg(mul(a, x)))
        if b != 0:
            load[(a, b)] = load.get((a, b), 0) + 1
N = (q - 1) ** 2
hist = {}
for a in range(1, q):
    for b in range(1, q):
        v = load.get((a, b), 0)
        hist[v] = hist.get(v, 0) + 1
def ff(v, j):
    r = 1
    for i in range(j):
        r *= (v - i)
    return r
M = [sum(c * ff(v, j) for v, c in hist.items()) / N for j in range(1, 7)]
mu = M[0]
# model for two full curves, each N_c distributed as fixed points of S_3 (factorial moments 1,1,1,0,...),
# independent: E(N1+N2)_j = sum_{i} C(j,i) E(N1)_i E(N2)_{j-i}
fm = [1, 1, 1, 1, 0, 0, 0]
model = [sum(comb(j, i) * fm[i] * fm[j - i] for i in range(j + 1)) for j in range(1, 7)]
print('q=%d |S_torus|=%d  load histogram on generic lines: %s' % (q, len(S), dict(sorted(hist.items()))))
print('  j :  M_j      mu^j     S_3xS_3 model')
for j in range(6):
    print('  %d : %8.4f %8.4f %8d' % (j + 1, M[j], mu ** (j + 1), model[j]))
