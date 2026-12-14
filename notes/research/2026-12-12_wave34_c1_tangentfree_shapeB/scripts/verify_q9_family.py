# Independent check of one member of the q = 9 family: A = {(x,x^3)} ∪ {(x,-x^3+x+3)} plus two slope points.
from gf import GF
from plane import Plane
q = 9; F = GF(q); P = Plane(q); M, A = F.mul, F.add
cube = lambda x: M[M[x][x]][x]
c, d, e = 2, 1, 3
S = set()
for x in range(q):
    S.add(x * q + cube(x)); S.add(x * q + A[A[M[c][cube(x)]][M[d][x]]][e])
assert len(S) == 2 * q
best = None
import itertools
for I in itertools.combinations(range(q), 2):
    T = S | {q * q + m for m in I}
    ld = P.loads(T)
    if min(ld) >= 1 and max(ld) <= 4:
        thru = [ld[col] for col in range(q)] + [ld[-1]]
        best = (I, len(T), sorted(set(thru))); break
print("q=9 family member (c,d,e)=(-1,1,3): slope set I, |S|, loads through R =", best)
