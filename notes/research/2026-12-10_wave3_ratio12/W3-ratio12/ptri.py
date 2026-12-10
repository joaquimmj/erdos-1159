import sys
from core import *
from pcl import pstatus
from c2scan import analyze
def norm(v,p):
    v=[x%p for x in v]
    for i in (2,1,0):
        pass
    # normalize to points() convention: (x,y,1),(x,1,0),(1,0,0)
    if v[2]: iz=pow(v[2],p-2,p); return (v[0]*iz%p,v[1]*iz%p,1)
    if v[1]: iy=pow(v[1],p-2,p); return (v[0]*iy%p,1,0)
    return (1,0,0)
def ptriangle(p):
    sq={x*x%p for x in range(1,p)}
    pts={norm((1,0,0),p),norm((0,1,0),p),norm((0,0,1),p)}
    for s in sq: pts|={norm((0,1,-s),p),norm((-s,0,1),p),norm((1,-s,0),p)}
    return pts
for p in map(int,sys.argv[1:]):
    P,Lines=build(p); idx={pt:i for i,pt in enumerate(P)}
    S=sorted(idx[x] for x in ptriangle(p)); ld=loads(S,Lines)
    print(p,len(S),min(ld),max(ld),Counter(ld))
    aff=affine(S,p,P,Lines); G,K=redei(aff,p)
    print(pstatus(G,K,p), dict(analyze(S,p,P,Lines)))
