import sys, random; sys.path.insert(0,'.')
from ff import *
G=PG(3,2); q=G.q
# Baer: points with all coords in prime field F_3 (elements 0,1,2 are F_3 in my rep)
baer=[i for i,P in enumerate(G.pts) if all(x<3 for x in P)]
print('baer',len(baer),census(G,baer))
# Hermitian x^4+y^4+z^4 = 0 (x^{sqrt q +1})
def pw(a,e):
    r=1
    for _ in range(e): r=G.mul[r][a]
    return r
herm=[i for i,P in enumerate(G.pts) if G.add[G.add[pw(P[0],4)][pw(P[1],4)]][pw(P[2],4)]==0]
print('herm',len(herm),census(G,herm))
rng=random.Random(11)
for k in range(4):
    R=rng.sample(range(G.n),22); print('rand22',census(G,R))
