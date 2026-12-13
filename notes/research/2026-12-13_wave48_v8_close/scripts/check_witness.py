"""Re-check a witness set (W43 format: list of homogeneous triples) in PG(2,q) built by plane.py:
all line loads in [1,4]; print the pencil profile and V at the point (0:1:0) and min_O V_O.
usage: python3 check_witness.py q file"""
import sys, ast
from fractions import Fraction
from plane import Plane
q = int(sys.argv[1]); P = Plane(q)
pts = ast.literal_eval('[' + open(sys.argv[2]).read().replace(') (', '), (') + ']')
S = set(P.point(t) for t in pts)
loads = [len(S.intersection(on)) for on in P.L]
assert min(loads) >= 1 and max(loads) <= 4
def V(O):
    ls = [loads[j] for j in P.through[O]]
    mu = Fraction(sum(ls), q + 1)
    return sum((x - mu) ** 2 for x in ls), tuple(ls.count(k) for k in range(1, 5)), int(O in S)
O = P.point((0, 1, 0))
print('|S| =', len(S), 'loads in [1,4]; at (0:1:0): V, profile, sigma =', V(O))
print('min over all points O of V_O =', min(V(o)[0] for o in range(P.N)))
