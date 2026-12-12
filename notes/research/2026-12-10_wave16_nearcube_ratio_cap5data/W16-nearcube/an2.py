import sys
from load import *
from collections import Counter
def setup(p,S,li,P,L):
    u=P[li]; Ss=set(S); Qi=[j for j in L[li] if j in Ss][0]; Q=P[Qi]
    aff,inf=affine_coords(p,S,u,Q)
    ctx,R=redei(p,aff); G,H,rem=split(p,ctx,R); assert not rem
    return aff,ctx,G,H
def ev(f,t,m,p):
    return int(f.subs({'T':t,'M':m})) if False else sum(int(c)*pow(t,i,p)*pow(m,j,p) for (i,j),c in f.to_dict().items())%p
def analyse(p,S,nl=2):
    P,L=inc(p); ld=loads(p,S)
    tang=[i for i in range(len(L)) if ld[i]==1]
    out=[]
    for li in tang[:nl]:
        aff,ctx,G,H=setup(p,S,li,P,L)
        d=len(aff)-p
        T,M=ctx.gens()
        GM=G.derivative('M'); GT=G.derivative('T')
        lam=Counter()
        loadmc={}
        for m in range(p):
            cnt=Counter((b-m*a)%p for a,b in aff)
            for c in range(p):
                x=cnt[c]; loadmc[(m,c)]=x
                if x>=3:
                    lam[(x, ev(GM,c,m,p)!=0)]+=1
        # discriminant in M
        D=G.resultant(GT,'T')  # poly in M
        # orders at m
        import flint
        Dd={k[1]:int(c) for k,c in D.to_dict().items()}
        degD=max(Dd) if Dd else -1
        pol=flint.nmod_poly([Dd.get(i,0) for i in range(degD+1)],p)
        ordtot=0; pred=0; mism=0
        for m in range(p):
            o=0; q=pol
            lin=flint.nmod_poly([-m%p,1],p)
            while q!=0 and q(m)==0:
                q=q//lin if False else divmod(q,lin)[0]; o+=1
            pr=sum(max(loadmc[(m,c)]-2,0) for c in range(p))
            ordtot+=o; pred+=pr; mism+= (o!=pr)
        out.append(dict(s=len(S),d=d,lam=dict(lam),degD=degD,dd1=d*(d-1),ord_rational=ordtot,pred=pred,mism=mism))
    return out
if __name__=='__main__':
    A=allsets(); p=int(sys.argv[1]); n=int(sys.argv[2])
    for S in A[p][:n]:
        for r in analyse(p,S): print(p,r)
