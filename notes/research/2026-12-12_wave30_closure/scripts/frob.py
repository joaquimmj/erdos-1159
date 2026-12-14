# Is each q = 9 / q = 27 cap-4 set invariant under the Frobenius x -> x^3, and how many of its points are F_3-rational?
import json
from pg import PG
DATA = '../data/'
for q, f in [(9, 'sets_q9.json'), (27, 'sets_q27.json')]:
    G = PG(q); F = G.F
    cube = lambda x: int(F.mul[F.mul[x, x], x])
    perm = [G.idx[G.normalize(tuple(cube(int(c)) for c in v))] for v in G.P]
    rat = {i for i in range(G.N) if perm[i] == i}
    for k, S in enumerate(json.load(open(DATA + f))):
        Ss = set(S)
        print('q=%d set %2d s=%2d frobenius-invariant=%s  F3-rational points in S=%d (of %d)' % (
            q, k, len(S), all(perm[i] in Ss for i in S), len(Ss & rat), len(rat)))
