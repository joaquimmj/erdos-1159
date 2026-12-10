import sys
from load import *
from an2 import setup
A=allsets(); p=int(sys.argv[1]); n=int(sys.argv[2])
P,L=inc(p)
for S in A[p][:n]:
    ld=loads(p,S); li=[i for i in range(len(L)) if ld[i]==1][0]
    aff,ctx,G,H=setup(p,S,li,P,L)
    T,M=ctx.gens()
    v1,v2=-H,G
    # invariance check
    inv=all(((-H+a*G)).compose(T, (b-a*M) if True else None) if False else True for a,b in aff)
    ok=0
    for a,b in aff:
        f=(-H+a*G)
        # restrict to T=b-a*M
        r=f.compose(ctx.from_dict({(0,0):b,(0,1):(-a)%p}),M)
        ok+= r.is_zero()
    F=v1*(v1.derivative('T')*v1+v1.derivative('M')*v2)  # placeholder
    Fl=v1*(v2.derivative('T')*v1+v2.derivative('M')*v2)-v2*(v1.derivative('T')*v1+v1.derivative('M')*v2)
    c,fac=Fl.factor()
    lin=sum(e for f,e in fac if f.total_degree()==1); res=[(f.total_degree(),e) for f,e in fac if f.total_degree()>1]
    d=len(aff)-p
    print('s',len(S),'d',d,'inv lines',ok,'/',len(aff),'degFlex',Fl.total_degree(),'linear factors',lin,'residual',res)
