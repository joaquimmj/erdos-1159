import sys
from collections import Counter
f,p,K=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
pts=set()
for l in open(f):
    l=l.strip()
    if not l or l[0]=='#': continue
    v=[int(x)%p for x in l.split()]
    # normalize
    i=next(j for j in range(3) if v[j]); inv=pow(v[i],p-2,p); v=tuple(x*inv%p for x in v)
    pts.add(v)
print(len(pts))
lines=[]
for a in range(p):
  for b in range(p): lines.append((1,a,b))
for b in range(p): lines.append((0,1,b))
lines.append((0,0,1))
assert len(lines)==p*p+p+1
c=Counter()
for L in lines:
  n=sum(1 for x in pts if (L[0]*x[0]+L[1]*x[1]+L[2]*x[2])%p==0)
  c[n]+=1
print(sorted(c.items()), "OK" if min(c)>=1 and max(c)<=K else "FAIL")
