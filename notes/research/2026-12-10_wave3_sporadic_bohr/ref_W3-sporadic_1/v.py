import numpy as np, sys, re, glob
from collections import Counter
def lines(p):
    L=[]
    for a in range(p):
        for b in range(p): L.append((a,b,1))
    for a in range(p): L.append((a,1,0))
    L.append((1,0,0)); return np.array(L)
def load(f):
    hdr=open(f).readline(); m=re.search(r'p=(\d+)',hdr)
    pts=np.loadtxt(f,comments='#',dtype=int).reshape(-1,3); return int(m.group(1)) if m else None,pts,hdr.strip()
def check(p,pts):
    pts=pts%p
    # normalize & dedupe
    S=set()
    for x in pts:
        x=list(x); i=next(j for j in (2,1,0) if x[j]%p)
        inv=pow(int(x[i]),p-2,p); S.add(tuple(int(v)*inv%p for v in x))
    P=np.array(sorted(S)); L=lines(p)
    M=(L@P.T)%p==0; cnt=M.sum(1)
    m=len(P); E=int(np.maximum(cnt-1,0).sum())
    blocking=(cnt>=1).all(); cap=cnt.max()
    # minimality: each point has a tangent line
    tang=((M[cnt==1]).sum(0)>0).all()
    return dict(n=len(pts),m=m,blocking=bool(blocking),cap=int(cap),min0=int(cnt.min()),E=E,quad=p*p-(m-1)*p+(E-m+1),minimal=bool(tang),spec=dict(sorted(Counter(cnt.tolist()).items())))
if __name__=='__main__':
    for f in sys.argv[1:]:
        p,pts,h=load(f); print(f.split('/')[-1],h,check(p,pts))
