import sys, numpy as np
from collections import Counter
def norm(v,p):
    v=[x%p for x in v]
    for x in v:
        if x: inv=pow(x,p-2,p); return tuple(y*inv%p for y in v)
    raise ValueError("zero")
def lines(p):
    L=[(0,0,1)]+[(0,1,c) for c in range(p)]+[(1,b,c) for b in range(p) for c in range(p)]
    return np.array(L,dtype=np.int64)
for f in sys.argv[1:]:
    hdr=open(f).readline(); p=int(f.split('PG2_')[1].split('_')[0])
    P=[tuple(map(int,l.split())) for l in open(f) if l.strip() and not l.startswith('#')]
    Pn=[norm(v,p) for v in P]
    assert len(set(Pn))==len(Pn), "dup points"
    A=np.array(Pn,dtype=np.int64); L=lines(p)
    assert len(L)==p*p+p+1
    cnt=((L@A.T)%p==0).sum(1)
    h=Counter(cnt.tolist())
    print(f, "p",p,"|S|",len(Pn),"min",cnt.min(),"max",cnt.max(),dict(sorted(h.items())))
