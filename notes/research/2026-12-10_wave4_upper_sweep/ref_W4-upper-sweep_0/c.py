import sys
from sympy import factorint
p=int(sys.argv[1]); N=p*p+p+1
# find primitive cubic x^3 - a x^2 - b x - c
def mul(u,v,coef):
    # poly mod x^3 = c0 + c1 x + c2 x^2 with coef (c0,c1,c2)
    r=[0]*5
    for i in range(3):
        for j in range(3): r[i+j]+=u[i]*v[j]
    for k in (4,3):
        t=r[k]; r[k]=0
        for i in range(3): r[k-3+i]+=t*coef[i]
    return [x%p for x in r[:3]]
def pw(u,e,coef):
    r=[1,0,0]
    while e:
        if e&1: r=mul(r,u,coef)
        u=mul(u,u,coef); e>>=1
    return r
Q=p**3-1; fac=factorint(Q)
import itertools
for c0,c1,c2 in itertools.product(range(1,p),range(p),range(p)):
    coef=(c0,c1,c2)
    x=[0,1,0]
    if pw(x,Q,coef)!=[1,0,0]: continue
    if all(pw(x,Q//q,coef)!=[1,0,0] for q in fac): break
# points: x^i mod scalars, i in Z_N ; line: coeff of x^2 ==0 (a hyperplane)
D=[]; u=[1,0,0]
for i in range(N):
    if u[2]==0: D.append(i)
    u=mul(u,[0,1,0],coef)
assert len(D)==p+1
best=[]
for m in range(2,N):
    if N%m: continue
    cnt=[0]*m
    for d in D: cnt[d%m]+=1
    if min(cnt)>=1: best.append((max(cnt),m))
best.sort(); print(p,N,best[:5])
