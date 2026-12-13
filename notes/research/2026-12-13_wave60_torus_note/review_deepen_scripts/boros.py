import collections, itertools, math
from gf import GF
p,r=5,3
F=GF(p,r); q=F.q; n=F.n
pts=set()
for x in range(1,q):
    x5=F.exp[(5*F.log[x])%n]; pts.add((x,x5,1)); pts.add((x,F.neg(x5),1))
pts|={(1,0,0),(0,1,0),(0,0,1)}
P=list(pts)
def dot(l,X): return F.add(F.add(F.mul(l[0],X[0]),F.mul(l[1],X[1])),F.mul(l[2],X[2]))
lines=[(1,b,c) for b in range(q) for c in range(q)]+[(0,1,c) for c in range(q)]+[(0,0,1)]
print(q,len(P),dict(sorted(collections.Counter(sum(1 for X in P if dot(l,X)==0) for l in lines).items())))
# stabiliser reps: all tame (s',t') with t' < n, all perms, all e: K=H'^(e) in Stab={diag(a,+-a^5)}
PERMS=list(itertools.permutations(range(3))); divs=[d for d in range(1,n+1) if n%d==0]
best=None
for tp in range(2,n):
    for sp_ in range(1,tp):
        if math.gcd(sp_,tp)!=1 or (sp_*tp*(tp-sp_))%p==0: continue
        for Pm in PERMS:
            tr=(sp_,tp,0); a=[tr[Pm[0]],tr[Pm[1]],tr[Pm[2]]]
            X=(a[0]-a[2])%n; Y=(a[1]-a[2])%n; d=(Y-5*X)%n
            for e in divs:
                if e==n: continue
                if (e*d)%n in (0,n//2):
                    if best is None or e*tp<best[0]: best=(e*tp,e,sp_,tp,Pm)
                    break
print('min e*t over tame reps of cyclic K<=Stab:',best,' n/10=',n/10)
