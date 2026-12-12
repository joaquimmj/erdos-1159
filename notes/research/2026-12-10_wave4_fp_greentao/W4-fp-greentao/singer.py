import sys
from analyze import norm, cross, line_stats, defect
from sympy import isprime, divisors, factorint
from sympy import Poly, symbols, GF
def find_irred(p):
    # x^3 + a x + b irreducible iff no root
    for a in range(p):
        for b in range(1,p):
            if all((x**3+a*x+b)%p for x in range(p)): return a,b
def mul(u,v,p,a,b):
    # elements as (c0,c1,c2) meaning c0+c1 t+c2 t^2, t^3 = -a t - b
    r=[0]*5
    for i in range(3):
        for j in range(3): r[i+j]+=u[i]*v[j]
    for k in (4,3):
        c=r[k]; r[k]=0
        r[k-2]-=a*c; r[k-3]-=b*c
    return tuple(x%p for x in r[:3])
def power(u,e,p,a,b):
    res=(1,0,0)
    while e:
        if e&1: res=mul(res,u,p,a,b)
        u=mul(u,u,p,a,b); e>>=1
    return res
def generator(p,a,b):
    q=p**3-1; fs=factorint(q)
    for c in range(1,p**3):
        u=(c%p,(c//p)%p,(c//p//p)%p)
        if u==(0,0,0): continue
        if all(power(u,q//f,p,a,b)!=(1,0,0) for f in fs): return u
def orbit(p,d):
    a,b=find_irred(p); g=generator(p,a,b); N=p*p+p+1
    h=power(g,N//d,p,a,b); pts=set(); x=(1,0,0)
    for j in range(d):
        pts.add(norm(x,p)); x=mul(x,h,p,a,b)
    return sorted(pts)
if __name__=="__main__":
    lo,hi=int(sys.argv[1]),int(sys.argv[2])
    for p in range(lo,hi):
        if not isprime(p) or p<5: continue
        N=p*p+p+1
        for d in divisors(N):
            if max(4,p//3)<=d<=4*p:
                R=orbit(p,d); st=line_stats(R,p)
                print(p,N,'d',d,'size',len(R),'maxload',max(st),'dist',dict(sorted(st.items())),'D',defect(st),flush=True)
