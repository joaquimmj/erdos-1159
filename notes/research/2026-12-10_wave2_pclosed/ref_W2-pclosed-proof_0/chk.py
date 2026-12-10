import sympy as sp
from fractions import Fraction as F
p,d=sp.symbols('p d')
K2=((p-1)*(d-1)-3)**2/p
c1=5-p-4/p
print(sp.simplify(9-K2-(d**2+d+1)*c1-3*(p-1)*d*(p-d)/p))
# HJ and K_loc^2 via discrepancy for small n
import itertools
def hj(n,q):
    bs=[];a,b=n,q
    while b:
        c=-(-a//b); bs.append(c); a,b=b,c*b-a
    return bs
import numpy as np
def kloc(n,q):
    bs=hj(n,q);r=len(bs)
    M=sp.zeros(r)
    for i in range(r):
        M[i,i]=-bs[i]
        if i+1<r: M[i,i+1]=M[i+1,i]=1
    rhs=sp.Matrix([bs[i]-2 for i in range(r)])  # K.E_i = b_i-2 ; K=sum a_j E_j
    a=M.LUsolve(rhs)
    return (a.T*M*a)[0],r,bs
bad=0;minr={}
for n in [5,7,11,13,17]:
    for q in range(1,n):
        k,r,bs=kloc(n,q); qq=pow(q,-1,n)
        f=-sum(b-2 for b in bs)+2-sp.Rational(q+qq+2,n)
        if sp.simplify(k-f)!=0: bad+=1
        c=r+k; eps=c-(5-n-sp.Rational(4,n))
        if q!=1 and eps<sp.Rational(n-3,2): bad+=1000
print('bad',bad)
