import sys,collections
def norm(v,p):
    for i in range(3):
        if v[i]%p:
            inv=pow(v[i],p-2,p); return tuple((x*inv)%p for x in v)
p=int(sys.argv[1]); fn=sys.argv[2]
S=[tuple(map(int,l.split())) for l in open(fn) if l.strip() and not l.startswith('#')]
S=[norm(v,p) for v in S]; assert len(set(S))==len(S) and all(v is not None for v in S)
P=[(1,y,z) for y in range(p) for z in range(p)]+[(0,1,z) for z in range(p)]+[(0,0,1)]
dist=collections.Counter()
for a in P:
    dist[sum(1 for v in S if (a[0]*v[0]+a[1]*v[1]+a[2]*v[2])%p==0)]+=1
print(p,len(S),sorted(dist.items()))
