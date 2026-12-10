import sys
from collections import Counter
f,p=sys.argv[1],int(sys.argv[2])
pts=[tuple(int(x)%p for x in l.split()) for l in open(f) if l.strip() and not l.startswith('#')]
def norm(v):
    for c in v:
        if c%p:
            inv=pow(c,p-2,p); return tuple(x*inv%p for x in v)
P=set(norm(v) for v in pts); assert len(P)==len(pts), "dup"
lines=[(1,a,b) for a in range(p) for b in range(p)]+[(0,1,b) for b in range(p)]+[(0,0,1)]
cnt=Counter()
for L in lines:
    k=sum(1 for x in P if (L[0]*x[0]+L[1]*x[1]+L[2]*x[2])%p==0); cnt[k]+=1
print(f,len(P),len(lines),sorted(cnt.items()))
