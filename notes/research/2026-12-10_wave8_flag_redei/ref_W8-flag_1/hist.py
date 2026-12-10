import sys, numpy as np
from fractions import Fraction as Fr
exec(open('offpair.py').read().split("for r in [3,4")[0])
from scipy.optimize import milp, LinearConstraint, Bounds
def test(sol,q,offs,label):
    Z=[sol.get(('z',b),0) for b in offs]
    X={k[1]:v for k,v in sol.items() if k[0]=='x'}
    cls=[]
    for k,v in sol.items():
        if k[0]=='w':
            i,M=k[1],k[2]; o=q+1-i
            u=[sol.get(('u',i,M,b),0) for b in offs]; sig=(u[1]+2*u[2])//v
            cls.append((i,M,v,o,sig))
    var=[]; 
    for ci,(i,M,w,o,sig) in enumerate(cls):
        for k in range(max(0,sig-o), min(sig//2,o)+1):
            if sig-2*k<=o and o-sig+k>=0: var.append((ci,k))
    n=len(var); rows=[]; rhs=[]
    def add(coef,b): rows.append(coef); rhs.append(b)
    for ci,(i,M,w,o,sig) in enumerate(cls):
        add([1 if v[0]==ci else 0 for v in var], w)
    nb=lambda ci,k:(cls[ci][3]-cls[ci][4]+k, cls[ci][4]-2*k, k)
    # U3 and OS and Q2 linear in u_m = sum_k h*n_m
    S_profiles=list(X)
    for m in range(3):
        for i in (1,2,3,4):
            add([nb(*v)[m] if cls[v[0]][0]==i else 0 for v in var], Z[m]*offs[m][i-1])
        for j in (2,3,4):
            add([nb(*v)[m]*sum(y[j-1] for y in cls[v[0]][1]) for v in var], Z[m]*j*T[j])
        for a in S_profiles:
            add([nb(*v)[m]*cls[v[0]][1].count(a) for v in var], Z[m]*X[a])
    for m in range(3):
        for m2 in range(m,3):
            add([nb(*v)[m]*(nb(*v)[m2]-(m==m2)) for v in var], Z[m]*(Z[m2]-(m==m2)))
    A=np.array(rows,dtype=float); b=np.array(rhs,dtype=float)
    res=milp(np.zeros(n),constraints=LinearConstraint(A,b,b),bounds=Bounds(0,np.inf),integrality=np.ones(n),options=dict(time_limit=120))
    print(label,"vars",n,"status",res.status); xr=np.round(res.x).astype(np.int64) if res.x is not None else None; print("  exact residual", None if xr is None else int(np.abs(np.array(rows,dtype=object).dot(xr.astype(object))-np.array(rhs,dtype=object)).max()), "neg", None if xr is None else int((xr<0).sum()))
    if res.status==2:
        r2=milp(np.zeros(n),constraints=LinearConstraint(A,b,b),bounds=Bounds(0,np.inf),integrality=np.zeros(n))
        print('   LP relaxation status',r2.status,r2.message)
for r in [4,5,6,7]:
    q=3*r+1; sol,x,z=ga['family'](r); T=tvec(q,2*q+3,0)
    offs=[(2*r+1-2*b,3*b,0,r+1-b) for b in range(3)]
    test(sol,q,offs,'a r=%d'%r)
for r in [11,13]:
    q=3*r+2; sol=gb['family'](r); T=tvec(q,2*q-1,3*q-5)
    offs=[(2*r+3-m,0,3*m,r-2*m) for m in range(3)]
    test(sol,q,offs,'b r=%d'%r)
