import collections,sys
from gf import GF
def loads(p,r,s,t):
    F=GF(p,r); q=F.q; n=F.n
    pts=set()
    for c in (0, n//2):   # kappa = 1, -1
        for lx in range(n):
            rhs=(c+t*lx)%n
            for ly in range(n):
                if (s*ly-rhs)%n==0: pts.add((F.exp[lx],F.exp[ly],1))
    pts|={(1,0,0),(0,1,0),(0,0,1)}
    P=list(pts)
    def dot(l,X): return F.add(F.add(F.mul(l[0],X[0]),F.mul(l[1],X[1])),F.mul(l[2],X[2]))
    lines=[(1,b,c) for b in range(q) for c in range(q)]+[(0,1,c) for c in range(q)]+[(0,0,1)]
    cnt=collections.Counter(sum(1 for X in P if dot(l,X)==0) for l in lines)
    return len(P),dict(sorted(cnt.items()))
for (r,s,t) in [(3,1,5),(3,2,5),(5,1,5),(5,2,5)]:
    print(3**r,(s,t),loads(3,r,s,t))
