import sys, numpy as np
def canon(v,p):
    v=[x%p for x in v]
    for i in range(3):
        if v[i]:
            inv=pow(v[i],-1,p); return tuple(x*inv%p for x in v)
    return None
def lines(p):
    # enumerate all nonzero triples, canonicalize, dedupe (independent of closed-form listing)
    s=set()
    a=np.arange(p)
    out=[]
    for x in range(p):
        for y in range(p):
            for z in range(p):
                if x==y==z==0: continue
                c=canon((x,y,z),p)
                if c not in s: s.add(c); out.append(c)
    return np.array(out,dtype=np.int64)
p=int(sys.argv[1]); f=sys.argv[2]
pts=[]
for ln in open(f):
    ln=ln.strip()
    if not ln or ln.startswith('#'): continue
    t=[int(u) for u in ln.replace(',',' ').split()[:3]]
    pts.append(t)
C=[canon(t,p) for t in pts]
assert None not in C
P=np.array(sorted(set(C)),dtype=np.int64)
L=lines(p) if p<=80 else None
if L is None:
    # large p: closed form + check count
    L=np.array([(0,0,1)]+[(0,1,c) for c in range(p)]+[(1,b,c) for b in range(p) for c in range(p)],dtype=np.int64)
assert len(L)==p*p+p+1
cnt=((L@P.T)%p==0).sum(1)
print(f.split('/')[-1],'p',p,'rows',len(pts),'distinct',len(P),'min',cnt.min(),'max',cnt.max())
