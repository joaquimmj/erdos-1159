import sys, numpy as np, collections
f=sys.argv[1]; p=int(sys.argv[2])
P=[tuple(int(x) for x in l.split()) for l in open(f) if l.strip() and not l.startswith('#')]
A=np.array(P,dtype=np.int64)%p
# normalize & dedupe
def norm(v):
    v=[x%p for x in v]
    for x in v:
        if x: inv=pow(x,p-2,p); return tuple(y*inv%p for y in v)
    raise
S=set(norm(v) for v in P); assert len(S)==len(P),(len(S),len(P))
lines=[(1,a,b) for a in range(p) for b in range(p)]+[(0,1,b) for b in range(p)]+[(0,0,1)]
L=np.array(lines,dtype=np.int64)
loads=((L@A.T)%p==0).sum(1)
print(f,len(P),len(lines),loads.min(),loads.max(),dict(sorted(collections.Counter(loads).items())))
