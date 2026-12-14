# independent checks: Bon identity, d_t/kappa, G' root L0, P0 least p, G' C-table
import sympy as sp, math
from fractions import Fraction as Fr
x=sp.symbols('x')
for J in range(0,25):
    lhs=sum((-1)**i*sp.binomial(x,i) for i in range(J+1))
    rhs=(-1)**J*sp.binomial(x-1,J)
    assert sp.expand(sp.expand_func(lhs-rhs))==0
print("Bon ok J<=24")
d=[None,None]+[sum(Fr((-1)**k,math.factorial(k)) for k in range(t+1)) for t in range(2,40)]
print("min d_t", min(d[2:]), "argmin", d.index(min(d[2:])))
kap=lambda dd: math.log(1/dd)/(1-dd)
print("kappa_t", [round(kap(float(d[t])),4) for t in range(2,9)], 1.5*math.log(3))
# G' function
g=lambda L: L/10-0.330*L/math.log(2*L)-math.log(5)-math.log((L/5+5)*(L/5+1))
lo,hi=100,400
for _ in range(100):
    m=(lo+hi)/2
    if g(m)>0: hi=m
    else: lo=m
print("L0",hi, hi/math.log(10))
print("g min on [L0,1e7] grid", min(g(hi+k*0.5) for k in range(200000)))
# Theorem G condition
def cond(p,C,t,e):
    J=2*math.ceil(C/2); Cp=C*(p-1)/(p-2)
    dt=float(d[t]); kt=kap(dt)
    if not (p>t and p>=(2*J+3)**2 and C<(p-1)/(e*t)): return False
    lhs=-kt*Cp
    rhs=math.log(5)-0.5*math.log(p)+math.log(sum((i+4)*t**i*e**(i-1)*Cp**i/math.factorial(i) for i in range(1,J+1)))
    return lhs>rhs
def leastp(C,t,e):
    lo,hi=1.0,400.0   # log10
    for _ in range(200):
        m=(lo+hi)/2
        if cond(10**m,C,t,e): hi=m
        else: lo=m
    return hi
for (t,C) in [(2,4),(2,6),(2,8),(3,4),(3,6),(3,8),(5,4)]:
    print(t,C,[round(leastp(C,t,e),1) for e in (1,10,100,1000,10**4)])
for t in (2,3):
  for e in (1,10,1000,10**6):
    p=10**100; C=1
    while cond(p,C+1,t,e): C+=1
    print("p=1e100 t",t,"e",e,"maxC",C)
# G' bound at p=1e100: compare
for t in (2,3):
  for e in (1,10,1000,10**6):
    L=100*math.log(10); print("G' bound",t,e, L/(5*math.log(t*e*L)))
