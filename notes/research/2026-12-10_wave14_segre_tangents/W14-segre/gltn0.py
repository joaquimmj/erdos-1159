#!/usr/bin/env python3
"""Check GLT_{n0}: triangles A,B,C in S whose sides are n0-lines (side points allowed).
F_A(X)=D_A(X)/E_{AX,A}, D_A(X)=prod_{l thru A, X not on l} l(X)^{n_l-n0},
E_{l,V}=prod_{P in l∩S, P!=V} lam_l(P,V), P x V = lam * lrep.  Prediction: ratio = (-1)^(s+1) (q odd)."""
import itertools,sys
sys.path.insert(0,'scratch/atk/W14-segre')
from glt import norm,plane,dot,load,det3,R
def crossraw(a,b,p): return ((a[1]*b[2]-a[2]*b[1])%p,(a[2]*b[0]-a[0]*b[2])%p,(a[0]*b[1]-a[1]*b[0])%p)
def lam(P,V,L,p):
    c=crossraw(P,V,p)
    for i in range(3):
        if L[i]: return c[i]*pow(L[i],-1,p)%p
for f,p,C in [('q7_cap4.txt',7,4),('q11_cap4.txt',11,4),('q13_cap5.txt',13,5),('q17_cap5.txt',17,5)]:
    S=load(R+f,p); s=len(S); pts=plane(p)
    n={L:sum(1 for P in S if dot(L,P,p)==0) for L in pts}
    on={L:[P for P in S if dot(L,P,p)==0] for L in pts}
    thru={P:[L for L in pts if dot(L,P,p)==0] for P in S}
    line=lambda P,Q: norm(crossraw(P,Q,p),p)
    for n0 in range(2,C+1):
        def F(A,X):
            v=1
            for L in thru[A]:
                if dot(L,X,p): v=v*pow(dot(L,X,p),(n[L]-n0)%(p-1),p)%p
            Lx=line(A,X); e=1
            for P in on[Lx]:
                if P!=A: e=e*lam(P,A,Lx,p)%p
            return v*pow(e,-1,p)%p
        tri=[t for t in itertools.combinations(S,3) if det3(*t,p) and all(n[line(a,b)]==n0 for a,b in ((t[0],t[1]),(t[1],t[2]),(t[0],t[2])))]
        vals=set()
        for A,B,Cc in tri[:400]:
            r=F(A,Cc)*F(B,A)*F(Cc,B)*pow(F(A,B)*F(B,Cc)*F(Cc,A),-1,p)%p
            vals.add(r if r<=1 else r-p)
        print(f,'n0=',n0,'#tri',len(tri),'ratios',vals,'pred',(-1)**(s+1))
