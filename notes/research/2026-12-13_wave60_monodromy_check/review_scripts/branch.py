from gf import *
from math import gcd
import collections
def polytrim(P):
    while P and P[-1]==0: P.pop()
    return P
def polymod(F,A,B):
    A=A[:]; inv=F['pw'](B[-1],F['q']-2)
    while len(polytrim(A))>=len(B):
        c=F['mul'](A[-1],inv); d=len(A)-len(B)
        for i,b in enumerate(B):
            A[i+d]=F['add'](A[i+d],F['neg'](F['mul'](c,b)))
        polytrim(A)
    return A
def pgcd(F,A,B):
    A=polytrim(A[:]);B=polytrim(B[:])
    while B: A,B=B,polymod(F,A,B)
    return A
def deriv(F,P):
    out=[]
    for i in range(1,len(P)):
        c=0
        for _ in range(i%F['p']): c=F['add'](c,P[i])
        out.append(c)
    return polytrim(out)
def elem(F,k):  # integer k as field element
    k%=F['p']; x=0
    for _ in range(k): x=F['add'](x,1)
    return x
def check(p,r,s,t):
    F=make_field(p,r); q=F['q']; u,v,up,vp=params(s,t)
    bad=(s*t*(t-s))%p==0
    res=[]
    kappas=F['exp'][:min(q-1,6)]
    allok=True; info=[]
    for kap in kappas:
        Z=[]
        for gam in F['exp']:
            P=[0]*(t+1)
            P[t]=F['pw'](kap,v); P[s]=F['neg'](F['mul'](F['pw'](kap,u),F['pw'](gam,vp))); P[0]=F['neg'](F['pw'](gam,up))
            g=pgcd(F,P,deriv(F,P))
            if len(g)>1: Z.append(gam)
        if not bad:
            num=F['mul'](elem(F,(-1)**(t-s)*s**s*(t-s)**(t-s)),1)
            wstar=F['mul'](num,F['pw'](elem(F,t**t),q-2))
            pred=[F['mul'](wstar,F['pw'](kap,q-2))]
            ok=(Z==pred)
        else:
            ok=None
        info.append((len(Z),ok))
    return bad,info
for (p,r,s,t) in [(7,1,1,3),(7,1,2,5),(5,1,3,7),(5,1,1,7),(7,1,3,8),(3,2,1,5),(3,3,1,5),(3,3,1,7),(3,2,1,2),(5,2,1,3),(5,2,2,7),(3,3,3,4),(3,3,1,4),(5,1,1,5),(2,4,1,4),(11,1,2,9),(3,2,1,3)]:
    print((p,r,s,t),check(p,r,s,t))
