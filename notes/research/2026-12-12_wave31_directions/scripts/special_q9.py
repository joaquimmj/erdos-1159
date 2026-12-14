"""Write the Baer subplane PG(2,3) and the Hermitian unital of PG(2,9) as point-index files."""
from plane import Plane
P = Plane(9)
F = P.F
sub = [i for i, (a, b, c) in enumerate(P.pts) if a < 3 and b < 3 and c < 3]  # F_3 = {0,1,2}
herm = [i for i, (a, b, c) in enumerate(P.pts)
        if F.add[F.add[F.pw(a, 4)][F.pw(b, 4)]][F.pw(c, 4)] == 0]
for name, S in (('baer', sub), ('unital', herm)):
    l = P.loads(S)
    print(name, len(S), min(l), max(l))
    open('../data/q9_%s.txt' % name, 'w').write(' '.join(map(str, S)))
