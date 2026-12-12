# For every cap-4 set and every tangent (d<p): verify identity
#  deg E = N - d(p+1-d) - Drop - eps_rat ; check smoothness of Gamma, factor E
from base import *
import sys
A=allsets()
def topform_sqfree(p,G,d):
    dd=G.to_dict(); co=[0]*(d+1)
    for (i,j),c in dd.items():
        if i+j==d: co[i]=int(c)
    f=flint.nmod_poly(co,p)
    return f.degree()==d and f.gcd(f.derivative()).degree()==0
summary=Counter(); bad=[]
for p in (5,7,11):
    P,L=inc(p)
    for S in A[p]:
        ld=loads(p,S); s=len(S)
        for li in [i for i in range(len(L)) if ld[i]==1]:
            aff,ctx,R,G,H=setup(p,S,li,P,L)
            d=G.total_degree()
            if d>=p: summary[(p,'d>=p')]+=1; continue
            D=G.discriminant('T'); Du=univ(p,D,ctx)
            drop=d*(d-1)-Du.degree()
            c0,fac=Du.factor()
            rat=sum(e for f,e in fac if f.degree()==1)
            Edeg=sum(e*f.degree() for f,e in fac if f.degree()>1)
            Esqf=all(e==1 for f,e in fac if f.degree()>1)
            t,cnt=secstats(p,aff)
            N=t[2]+t[3]+t[4]+t[5]; Rr=sum((k-2)*t[k] for k in t if k>=2)
            eps=rat-Rr
            ident = (Edeg == N-d*(p+1-d)-drop-eps)
            # smoothness: rational points
            GT=G.derivative('T'); GM=G.derivative('M')
            ratsing=0
            for (m,c),x in cnt.items():
                if x>=2:
                    if int(GM(c,m))%p==0 and int(GT(c,m))%p==0: ratsing+=1
            # nonrational singular: gcd(E, Res_T(G,G_M))
            R2=univ(p,G.resultant(GM,'T'),ctx)
            Epoly=flint.nmod_poly([1],p)
            for f,e in fac:
                if f.degree()>1: Epoly*=f**e
            g=Epoly.gcd(R2).degree() if R2.degree()>=0 and not R2.is_zero() else -1
            key=(p,s,d,drop,eps,Edeg,N-d*(p+1-d),ident,Esqf,ratsing,g,topform_sqfree(p,G,d))
            summary[key]+=1
for k in sorted(summary,key=str): print(k,summary[k])
