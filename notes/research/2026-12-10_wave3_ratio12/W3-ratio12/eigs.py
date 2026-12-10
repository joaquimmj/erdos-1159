from core import *
def eigdata(S,p,P,Lines):
    aff=affine(S,p,P,Lines); G,K=redei(aff,p)
    v1={k:(-c)%p for k,c in K.items()}; v2=G
    out=Counter()
    for T in range(p):
        for m in range(p):
            pts=[(a,b) for (a,b) in aff if (T+a*m-b)%p==0]; k=len(pts)
            if ev(v1,T,m,p) or ev(v2,T,m,p): continue
            A=[[ev(dT(v1,p),T,m,p),ev(dm(v1,p),T,m,p)],[ev(dT(v2,p),T,m,p),ev(dm(v2,p),T,m,p)]]
            tr=(A[0][0]+A[1][1])%p; de=(A[0][0]*A[1][1]-A[0][1]*A[1][0])%p
            eig=tuple(sorted(x for x in range(p) if (x*x-tr*x+de)%p==0))
            out[(k,eig)]+=1
    return out,G,K
