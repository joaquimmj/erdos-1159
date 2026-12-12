from fractions import Fraction as Fr
import sympy as sp
def hj(n,q):
    b=[]
    while q>0:
        c=-(-n//q); b.append(c); n,q=q,c*q-n
    return b
def c(p,q):
    b=hj(p,q); return len(b)-sum(x-2 for x in b)+2-Fr(q+pow(q,-1,p)+2,p)
# direct discrepancy check of K_loc^2 for small p
import numpy as np
def kloc2(p,q):
    b=hj(p,q); r=len(b)
    M=sp.zeros(r,r)
    for i in range(r):
        M[i,i]=-b[i]
        if i+1<r: M[i,i+1]=M[i+1,i]=1
    # K.E_i = b_i-2 ; a = M^{-1}(b-2)
    a=M.LUsolve(sp.Matrix([x-2 for x in b]))
    return (a.T*M*a)[0]
bad=0
for p in [5,7,11,13,17,19,23]:
    for q in range(1,p):
        if Fr(str(kloc2(p,q)))!=c(p,q)-len(hj(p,q)): bad+=1
print("kloc mismatches",bad)
for p in [x for x in range(5,402) if sp.isprime(x)]:
    c1=c(p,1); assert c1==5-p-Fr(4,p)
    e=sorted((c(p,q)-c1,q) for q in range(2,p))
    assert e[0][0]>=Fr(p-3,2)
    mn=e[0][0]; arg=[q for v,q in e if v==mn]
    if mn!=Fr(p*p-1,2*p) or sorted(arg)!=sorted({2,pow(2,-1,p)}): print("min fail",p,mn,arg)
print("lemma ok")
p,d,=sp.symbols('p d')
K2=((p-1)*(d-1)-3)**2/p
print(sp.simplify(9-K2-(d**2+d+1)*(5-p-4/p)-3*(p-1)*d*(p-d)/p))
