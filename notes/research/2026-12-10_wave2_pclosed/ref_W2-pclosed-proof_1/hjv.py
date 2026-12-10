from fractions import Fraction as Fr
def hj(n,q):
    b=[]
    while q>0:
        c=-(-n//q); b.append(c); n,q=q,c*q-n
    return b
def c(p,q):
    b=hj(p,q); qq=pow(q,-1,p)
    return len(b)-sum(x-2 for x in b)+2-Fr(q+qq+2,p)
from sympy import primerange
bad=[]
for p in primerange(5,401):
    c1=c(p,1); assert c1==5-p-Fr(4,p)
    ex={q:c(p,q)-c1 for q in range(2,p)}
    m=min(ex.values()); arg=[q for q in ex if ex[q]==m]
    if m!=Fr(p*p-1,2*p) or sorted(arg)!=sorted({2,pow(2,-1,p)}): bad.append((p,m,arg))
    if any(e< Fr(p-3,2)+Fr(4,p) for e in ex.values()): bad.append(('LB',p))
print("bad",bad)
# verify K_loc^2 via discrepancy for small p
import sympy as sp
for p in [5,7,11,13]:
  for q in range(1,p):
    b=hj(p,q); r=len(b)
    M=sp.zeros(r,r)
    for i in range(r):
        M[i,i]=-b[i]
        if i+1<r: M[i,i+1]=M[i+1,i]=1
    # K_res.E_i = b_i-2 ; K_res = pi*K + sum a_j E_j => sum a_j E_j.E_i = b_i-2
    a=M.solve(sp.Matrix([x-2 for x in b]))
    K2=(a.T*M*a)[0]
    assert K2 == -sum(x-2 for x in b)+2-sp.Rational(q+pow(q,-1,p)+2,p), (p,q)
print("K2 ok")
