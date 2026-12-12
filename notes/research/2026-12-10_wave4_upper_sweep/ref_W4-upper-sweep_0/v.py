import sys, numpy as np, re
from collections import Counter
f=sys.argv[1]; p=int(sys.argv[2])
S=[tuple(map(int,l.split())) for l in open(f) if l.strip() and not l.startswith('#')]
S=np.array(S,dtype=np.int64)%p
# normalize points
def norm(v):
    v=[int(x)%p for x in v]
    for i in range(3):
        if v[i]:
            inv=pow(v[i],p-2,p); return tuple((x*inv)%p for x in v)
    return None
pts=set(norm(r) for r in S)
assert None not in pts
print(p,len(S),len(pts))
L=[]
for a in range(p):
    for b in range(p): L.append((1,a,b))
for b in range(p): L.append((0,1,b))
L.append((0,0,1))
L=np.array(L,dtype=np.int64)
P=np.array(sorted(pts),dtype=np.int64)
M=(L@P.T)%p==0
c=M.sum(1)
print(len(L),'min',c.min(),'max',c.max(),dict(sorted(Counter(c.tolist()).items())))
