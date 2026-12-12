from fractions import Fraction as Fr
import sympy as sp
from hj import hj,cval
def direct(p,q):
    b=hj(p,q); r=len(b)
    M=sp.zeros(r,r)
    for i in range(r):
        M[i,i]=-b[i]
        if i+1<r: M[i,i+1]=M[i+1,i]=1
    rhs=sp.Matrix([bi-2 for bi in b])  # K.E_j = b_j-2  ; K_loc = sum a_i E_i, M a = rhs
    a=M.LUsolve(rhs)
    K2=(a.T*M*a)[0]
    return r+Fr(int(sp.numer(K2)),int(sp.denom(K2)))
bad=0
for p in [5,7,11,13,17,19,23,29,31]:
    for q in range(1,p):
        if direct(p,q)!=cval(p,q): bad+=1
print("formula mismatches",bad)
from sympy import primerange
worst=[]
for p in primerange(5,400):
    c1=cval(p,1)
    m=min(cval(p,q)-c1 for q in range(2,p))
    worst.append((m-Fr(p-3,2),p))
    assert m==Fr(p*p-1,2*p), (p,m)
print("min excess equals (p^2-1)/(2p) for all primes 5..400; min margin over (p-3)/2:",min(worst))
