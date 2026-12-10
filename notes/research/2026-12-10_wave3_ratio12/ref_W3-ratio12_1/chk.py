import json,sys,itertools
from collections import Counter
import sympy as sp
p=7
P=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
def dot(u,v): return sum(a*b for a,b in zip(u,v))%p
Lines=[[i for i,pt in enumerate(P) if dot(l,pt)==0] for l in P]
sets=json.load(open('../W3-ratio12/hesse7.json'))
print(len(sets))
for S in sets[:30]:
    ld=[len(set(L)&set(S)) for L in Lines]
    c=Counter(ld); mn=all(any(ld[li]==1 for li,L in enumerate(Lines) if i in L) for i in S)
    ntan=Counter(sum(1 for li,L in enumerate(Lines) if i in L and ld[li]==1) for i in S)
    print(len(S),dict(c),mn,dict(ntan)) if S is sets[0] else None
    assert dict(c)=={1:36,2:12,4:9} and mn
S=sets[0]
# own normalisation: pick Q0 in S, a tangent line through Q0 -> line at infinity, Q0 -> (0,1,0)
T,m=sp.symbols('T m')
ld=[len(set(L)&set(S)) for L in Lines]
Q=S[0]; tl=[li for li,L in enumerate(Lines) if ld[li]==1 and Q in L][0]
l=P[tl]; q=P[Q]
# find matrix M with rows (xf,yf,l): Q -> (0,*,0)
import random
random.seed(1)
while True:
    xf=tuple(random.randrange(p) for _ in range(3)); yf=tuple(random.randrange(p) for _ in range(3))
    if dot(xf,q)==0 and dot(yf,q)!=0:
        M=sp.Matrix([xf,yf,l])
        if M.det()%p: break
aff=[]
for i in S:
    if i==Q: continue
    v=sp.Matrix(P[i]); w=M*v; z=int(w[2])%p; iz=pow(z,p-2,p)
    aff.append((int(w[0])*iz%p,int(w[1])*iz%p))
print(aff)
H=sp.Poly(sp.prod([T+a*m-b for a,b in aff]),T,m,modulus=p)
# division: H = G(T^p-T)+K(m^p-m)
G=sp.Poly(0,T,m,modulus=p);K=sp.Poly(0,T,m,modulus=p);R=H
while not R.is_zero:
    (i,j),c=R.terms()[0]
    # pick any term with i>=p or j>=p
    big=[(e,c) for e,c in R.terms() if e[0]>=p or e[1]>=p]
    if not big: break
    (i,j),c=max(big,key=lambda t:sum(t[0]))
    if i>=p:
        mon=sp.Poly(c*T**(i-p)*m**j,T,m,modulus=p); G+=mon; R-=mon*sp.Poly(T**p-T,T,m,modulus=p)
    else:
        mon=sp.Poly(c*T**i*m**(j-p),T,m,modulus=p); K+=mon; R-=mon*sp.Poly(m**p-m,T,m,modulus=p)
print('remainder',R)
print('degG',G.total_degree(),'degK',K.total_degree())
v1=-K; v2=G  # v = -K dT + G dm
res=Counter(); rats=[]
for t0 in range(p):
  for m0 in range(p):
    if v1.eval({T:t0,m:m0})%p or v2.eval({T:t0,m:m0})%p: continue
    A=[[int(v1.diff(T).eval({T:t0,m:m0}))%p,int(v1.diff(m).eval({T:t0,m:m0}))%p],[int(v2.diff(T).eval({T:t0,m:m0}))%p,int(v2.diff(m).eval({T:t0,m:m0}))%p]]
    k=sum(1 for a,b in aff if (t0+a*m0-b)%p==0)
    tr=(A[0][0]+A[1][1])%p; de=(A[0][0]*A[1][1]-A[0][1]*A[1][0])%p
    eig=sorted(x for x in range(p) if (x*x-tr*x+de)%p==0)
    rad = A[0][1]==0 and A[1][0]==0 and A[0][0]==A[1][1]
    rat=None
    if len(eig)==2 and eig[0]: rat=eig[1]*pow(eig[0],p-2,p)%p
    res[(k,tuple(eig) if rad else ('ratio',rat,'det0' if de==0 else ''), 'rad' if rad else '')]+=1
print(res)
# count all singular points over closure in affine chart via resultant
g=sp.gcd(v1.as_expr(),v2.as_expr()); print('gcd',g)
r=sp.Poly(sp.resultant(v1.as_expr(),v2.as_expr(),T),m,modulus=p)
print('resultant deg',r.degree(), sp.factor_list(r.as_expr(),modulus=p))
