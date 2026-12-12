# verify Lemma 1: on l_P (T=b0-a0 t, m=t): G|l = -phi, (K_T - a0 G_T)|l = c,
# eigen along l_P = -phi'(t0), normal eigen = -c(t0); Lagrange phi'(t0)=sum_{u!=t0}F(u)/(t0-u); rho_P+rho_Q=1
import sys,json
from core import *
def restrict(Pd,a0,b0,p):
    from math import comb
    out=[0]*(1+max(i+j for (i,j) in Pd))
    for (i,j),c in Pd.items():
        for k in range(i+1):
            out[j+k]=(out[j+k]+comb(i,k)*pow(b0,i-k,p)*pow(-a0,k,p)*c)%p
    return flint.nmod_poly(out,p)
def check(S,p,P,Lines):
    aff=affine(S,p,P,Lines); G,K=redei(aff,p)
    v1={k:(-c)%p for k,c in K.items()}; v2=G
    W=tpt(p); bad=0; n=0; rho={}
    for (a0,b0) in aff:
        F=F_P(aff,(a0,b0),p); phi=F%W; c=(F-phi)//W
        Gl=restrict(G,a0,b0,p)
        cl=restrict({k:v for k,v in {**{kk:0 for kk in K}}.items()},a0,b0,p)
        KT=dT(K,p); GT=dT(G,p)
        cc={}
        for k_,v in KT.items(): cc[k_]=(cc.get(k_,0)+v)%p
        for k_,v in GT.items(): cc[k_]=(cc.get(k_,0)-a0*v)%p
        cc={k_:v for k_,v in cc.items() if v}
        if Gl+phi!=0: bad+=1
        if restrict(cc,a0,b0,p)!=c if cc else c!=0: bad+=1
        dphi=phi.derivative(); dF=F.derivative()
        for t0 in range(p):
            T,m=(b0-a0*t0)%p,t0
            if phi(t0)!=0: continue
            n+=1
            A=[[ev(dT(v1,p),T,m,p),ev(dm(v1,p),T,m,p)],[ev(dT(v2,p),T,m,p),ev(dm(v2,p),T,m,p)]]
            u=(-a0%p,1); Au=((A[0][0]*u[0]+A[0][1]*u[1])%p,(A[1][0]*u[0]+A[1][1]*u[1])%p)
            if Au!=((-int(dphi(t0))*u[0])%p,(-int(dphi(t0))*u[1])%p): bad+=1
            tr=(A[0][0]+A[1][1])%p
            if (tr-(-int(dphi(t0))-int(c(t0))))%p: bad+=1
            lag=sum(int(F(uu))*pow(t0-uu,p-2,p) for uu in range(p) if uu!=t0)%p
            if lag!=int(dphi(t0)): bad+=1
            if int(dF(t0)) and int(dphi(t0)):
                rho[((T,m),(a0,b0))]=int(dphi(t0))*pow(int(dF(t0)),p-2,p)%p
    # pairs
    byx=defaultdict(list)
    for (x,P0),r in rho.items(): byx[x].append(r)
    for x,rs in byx.items():
        if len(rs)==2 and (rs[0]+rs[1]-1)%p: bad+=1
    return n,bad
if __name__=="__main__":
    p=int(sys.argv[1]);P,Lines=build(p); tot=[0,0,0]
    for fn in sys.argv[3:]:
        for S in json.load(open(fn))[:int(sys.argv[2])]:
            if len(S)-p-1>=p: continue
            n,b=check(S,p,P,Lines); tot[0]+=1; tot[1]+=n; tot[2]+=b
    print('sets',tot[0],'rational sing checks',tot[1],'failures',tot[2])
