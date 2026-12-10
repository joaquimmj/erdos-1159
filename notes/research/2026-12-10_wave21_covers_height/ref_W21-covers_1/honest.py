exec(open('tang.py').read().split("common=")[0])
import numpy as np, itertools
common=list(set.intersection(*[set(o) for o in conics])); p0=common[0]; v=verts[p0][0]
t=grad(coefs[0],v)
linesthru=[P for P in S if P in G.L[verts[p0][2]]]
print("lines thru p0",[norm(G.P[P]) if not isinstance(P,tuple) else P for P in linesthru][:2],"tangent",t)
print("tangent equals an arrangement line?", any(norm(G.P[P])==t for P in linesthru) if not isinstance(linesthru[0],tuple) else None)
# pairwise multiplicity at p0: count common points over F_27 of pairs sharing only p0
pts=G.P
def ev(c,X):
    a,b,d,e,g,f=c;x,y,z=X; r=0
    for tt in (M[a][M[x][x]],M[b][M[y][y]],M[d][M[x][y]],M[e][M[y][z]],M[g][M[x][z]],M[f][M[z][z]]): r=A[r][tt]
    return r
onC=[set(i for i,X in enumerate(pts) if ev(c,X)==0) for c in coefs]
print("points per conic",set(len(o) for o in onC))
from collections import Counter
print("pairwise common F27 points by shared-vertex count", Counter((len(set(conics[i])&set(conics[j])),len(onC[i]&onC[j])) for i,j in itertools.combinations(range(26),2)))
allc=set.intersection(*onC); print("points common to all 26",len(allc))
