# For k = 2 B0 sets (all q+1 lines through R of load 2) merge G-orbits under the full stabiliser of R in PGL(3,q):
# apply the collineation (X:Y:Z) -> (Z : Y : X - cZ), which fixes R and sends the column x = c to ell_inf,
# and test G-orbit membership.  Also identify the wave-34 reviewer witness.
import sys, json
from common import Geo
q, fn = int(sys.argv[1]), sys.argv[2]
geo = Geo(q); F = geo.F
orbs = [d for d in json.load(open(fn)) if d['k'] == 2]
def canon(A, I):
    return min(geo.img(g, A, I) for g in geo.G)
def to_proj(A, I):
    return [(x, y, 1) for (x, y) in A] + [(1, m, 0) for m in I]
def from_proj(P):
    A, I = [], []
    for (X, Y, Z) in P:
        if Z == 0:
            assert X != 0; I.append(F.mul[Y][F.inv[X]])
        else:
            iz = F.inv[Z]; A.append((F.mul[X][iz], F.mul[Y][iz]))
    return A, I
cans = [canon(tuple(map(tuple, d['A'])), tuple(d['I'])) for d in orbs]
for i, d in enumerate(orbs):
    A, I = tuple(map(tuple, d['A'])), tuple(d['I'])
    hits = []
    for c in range(q):
        P2 = [(Z, Y, F.sub[X][F.mul[c][Z]]) for (X, Y, Z) in to_proj(A, I)]
        A2, I2 = from_proj(P2)
        assert all(sum(1 for (x, y) in A2 if x == cc) == 2 for cc in range(q)) and len(I2) == 2
        hits.append(cans.index(canon(tuple(A2), tuple(I2))))
    print('k=2 orbit', i, 'size', d['size'], 'G-stab', d['stab'], '-> orbits reached by moving column c to ell_inf:', hits)
W = ((0,0),(0,1),(1,2),(1,4),(2,3),(2,4),(3,3),(3,4),(4,3),(4,4)), (3,4)
if q == 5: print('reviewer witness is k=2 orbit', cans.index(canon(*W)))
