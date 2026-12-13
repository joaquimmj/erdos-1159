# independent reviewer code: GF(p^r) by own irreducible search, PG(2,q), D, tau_t via HiGHS
import sys, itertools, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
def gf(p,r):
    if r==1:
        add=lambda a,b:(a+b)%p; mul=lambda a,b:(a*b)%p; return list(range(p)),add,mul
    # find monic irreducible of degree r by brute force (no roots / no factor) -- use primitive test via order
    def pmul(a,b,m):
        res=[0]*(2*r-1)
        for i in range(r):
            for j in range(r): res[i+j]=(res[i+j]+a[i]*b[j])%p
        for k in range(2*r-2,r-1,-1):
            c=res[k]
            if c:
                res[k]=0
                for i in range(r): res[k-r+i]=(res[k-r+i]-c*m[i])%p
        return tuple(res[:r])
    for m in itertools.product(range(p),repeat=r):
        if m[0]==0: continue
        # check x has order dividing q-1 and field: test that all nonzero elements invertible via powering x
        x=tuple([0,1]+[0]*(r-2)); e=tuple([1]+[0]*(r-1)); cur=e; seen=set()
        for k in range(p**r-1):
            cur=pmul(cur,x,m); seen.add(cur)
        if len(seen)==p**r-1 and cur==e: break
    els=list(itertools.product(range(p),repeat=r)); idx={v:i for i,v in enumerate(els)}
    A=[[idx[tuple((a[k]+b[k])%p for k in range(r))] for b in els] for a in els]
    M=[[idx[pmul(a,b,m)] for b in els] for a in els]
    return list(range(len(els))),(lambda a,b:A[a][b]),(lambda a,b:M[a][b])
def plane(p,r):
    q=p**r; F,add,mul=gf(p,r)
    inv={a:next(b for b in F if mul(a,b)==1) for a in F if a}
    pts=[(1,a,b) for a in F for b in F]+[(0,1,a) for a in F]+[(0,0,1)]
    N=len(pts)
    inc=np.zeros((N,N),dtype=np.int8)
    for j,L in enumerate(pts):
        for i,P in enumerate(pts):
            s=add(add(mul(P[0],L[0]),mul(P[1],L[1])),mul(P[2],L[2]))
            if s==0: inc[j,i]=1
    return q,F,add,mul,inv,pts,{v:i for i,v in enumerate(pts)},inc
def tau(inc,W,t,tl=300):
    N=inc.shape[0]; inc=inc.astype(np.int64)
    w=inc[W].sum(0) if len(W) else np.zeros(N,dtype=np.int64); need=np.maximum(t-w,0)
    free=np.setdiff1d(np.arange(N),W); M=inc[free].T; rows=need>0
    res=milp(c=np.ones(len(free)),constraints=LinearConstraint(M[rows],lb=need[rows],ub=np.inf),integrality=np.ones(len(free)),bounds=Bounds(0,1),options={'time_limit':tl})
    return round(res.fun), res.status, getattr(res,'mip_dual_bound',None)
