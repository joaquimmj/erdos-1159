"""Re-check a witness set file (tuples of homogeneous coordinates) and report: loads, line
counts t_k, the pencil variance V_P at every point (histogram), and the collineation-free data."""
import sys, ast
from fractions import Fraction
from collections import Counter
from plane import Plane
q = int(sys.argv[1]); P = Plane(q)
S = set(P.point(v) for v in ast.literal_eval('[' + open(sys.argv[2]).read().replace(') (', '), (') + ']'))
loads = [len(S.intersection(on)) for on in P.L]
assert 1 <= min(loads) and max(loads) <= 4
t = Counter(loads)
print('q=%d |S|=%d loads ok, t=%s' % (q, len(S), dict(sorted(t.items()))))
H = Counter()
for i in range(P.N):
    ns = [loads[j] for j in P.through[i]]
    V = Fraction(sum(n * n for n in ns)) - Fraction(sum(ns) ** 2, q + 1)
    H[(V, int(i in S), tuple(Counter(ns).get(k, 0) for k in range(1, 5)))] += 1
for k in sorted(H)[:8]:
    print('  V=%s (%.3f) inS=%d profile=%s  #points=%d' % (k[0], float(k[0]), k[1], k[2], H[k]))
print('  min V over S-points:', min(k[0] for k in H if k[1]), ' over non-S points:', min(k[0] for k in H if not k[1]))
