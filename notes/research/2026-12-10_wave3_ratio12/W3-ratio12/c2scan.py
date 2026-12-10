import sys,json
from core import *
def analyze(S,p,P,Lines,verbose=False):
    aff=affine(S,p,P,Lines)
    G,K=redei(aff,p)
    v1={k:(-c)%p for k,c in K.items()}; v2=G
    out=Counter()
    for T in range(p):
        for m in range(p):
            pts=[(a,b) for (a,b) in aff if (T+a*m-b)%p==0]
            k=len(pts)
            if ev(v1,T,m,p) or ev(v2,T,m,p): out[(k,'ns')]+=1; continue
            A=[[ev(dT(v1,p),T,m,p),ev(dm(v1,p),T,m,p)],[ev(dT(v2,p),T,m,p),ev(dm(v2,p),T,m,p)]]
            if k==2:
                # eigenvalue along l_P direction: l_P = T + a m - b ; direction tangent to l_P: (dT,dm)=(-a,1)
                res=[]
                for (a,b) in pts:
                    u=(-a%p,1); Au=((A[0][0]*u[0]+A[0][1]*u[1])%p,(A[1][0]*u[0]+A[1][1]*u[1])%p)
                    # Au = lam u
                    lam=Au[1]
                    assert (Au[0]-lam*u[0])%p==0
                    res.append(lam)
                r=res[1]*pow(res[0],p-2,p)%p if res[0] else None
                out[(k,'ratio',min(r,pow(r,p-2,p)) if r else r)]+=1
            else:
                rad=A[0][1]==0 and A[1][0]==0 and A[0][0]==A[1][1]
                out[(k,'rad' if rad else 'nonrad', A[0][0]!=0)]+=1
    return out
if __name__=="__main__":
    p=int(sys.argv[1]); P,Lines=build(p)
    for S in json.load(open(sys.argv[2]))[:int(sys.argv[3])]:
        ld=loads(S,Lines)
        print(len(S),max(ld),dict(analyze(S,p,P,Lines)))
