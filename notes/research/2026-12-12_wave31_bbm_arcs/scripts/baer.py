"""Write the Baer subplane PG(2,p) inside PG(2,p^2) (points with all coordinates
in the prime subfield) as point indices.  Usage: python3 baer.py q out"""
import sys
from plane import Plane
q = int(sys.argv[1])
P = Plane(q)
p = P.F.p
S = [i for i, x in enumerate(P.pts) if all(c < p for c in x)]
open(sys.argv[2], 'w').write(' '.join(map(str, S)) + '\n')
print(len(S), sorted(set(P.loads(S))))
