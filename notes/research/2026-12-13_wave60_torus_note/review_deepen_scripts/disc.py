import sympy as sp
from math import gcd
k,g,a=sp.symbols('k g a')
def params(s,t):
    # u,v>=0 with s v - t u = 1 ; u',v'>=0 with u'(t-s) - v' t = 1
    v=next(v for v in range(t+1) if (s*v-1)%t==0); u=(s*v-1)//t
    up=next(x for x in range(1,t+1) if (x*(t-s)-1)%t==0); vp=(up*(t-s)-1)//t
    return u,v,up,vp
res={}
for t in range(3,9):
    for s in range(1,t):
        if gcd(s,t)!=1: continue
        u,v,up,vp=params(s,t)
        P=k**v*a**t-k**u*g**vp*a**s-g**up
        D=sp.Poly(sp.discriminant(P,a),k,g)
        for p in (3,5,7):
            if (s*t*(t-s))%p: continue
            terms=[(m,c%p) for m,c in D.terms() if c%p]
            res[(s,t,p)]=terms
            print((s,t),'p=',p,terms, 'b0 parity', 'odd' if len(terms)==1 and terms[0][0][1]%2 else ('even' if len(terms)==1 else 'NOT MONOMIAL'))
