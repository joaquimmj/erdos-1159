import collections,sys
from gf import GF
def loads(p,r):
    F=GF(p,r); q=F.q; n=F.n
    nu=F.exp[1]  # generator: a non-square
    pts=set()
    for x in range(1,q):
        x3=F.exp[(3*F.log[x])%n]
        pts.add((x,x3,1)); pts.add((x,F.mul(nu,x3),1))
    pts|={(1,0,0),(0,1,0),(0,0,1)}
    P=list(pts)
    def dot(l,X): return F.add(F.add(F.mul(l[0],X[0]),F.mul(l[1],X[1])),F.mul(l[2],X[2]))
    lines=[(1,b,c) for b in range(q) for c in range(q)]+[(0,1,c) for c in range(q)]+[(0,0,1)]
    return len(P),dict(sorted(collections.Counter(sum(1 for X in P if dot(l,X)==0) for l in lines).items()))
for r in map(int,sys.argv[1:]): print(3**r,loads(3,r))
