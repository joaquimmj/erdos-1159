import sys,collections
from gf import GF
def loads(p,r):
    F=GF(p,r); q=F.q; n=F.n
    pts=set()
    for x in range(1,q):
        x3=F.exp[(3*F.log[x])%n]
        pts.add((x,x3,1)); pts.add((x,F.neg(x3),1))
    pts|={(1,0,0),(0,1,0),(0,0,1)}
    # all points normalized; enumerate lines a x + b y + c z=0 normalized
    def dot(l,P): 
        return F.add(F.add(F.mul(l[0],P[0]),F.mul(l[1],P[1])),F.mul(l[2],P[2]))
    lines=[(1,b,c) for b in range(q) for c in range(q)]+[(0,1,c) for c in range(q)]+[(0,0,1)]
    cnt=collections.Counter()
    P=list(pts)
    for l in lines:
        cnt[sum(1 for X in P if dot(l,X)==0)]+=1
    return dict(sorted(cnt.items()))
for r in map(int,sys.argv[1:]):
    print(3**r,loads(3,r))
