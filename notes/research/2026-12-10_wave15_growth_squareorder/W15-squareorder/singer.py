import numpy as np, itertools, sys
from functools import lru_cache
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def polymulmod(a,b,mod,p):
    # a,b lists low->high, mod monic list low->high deg n
    n=len(mod)-1
    r=[0]*(2*n-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                r[i+j]=(r[i+j]+x*y)%p
    for k in range(2*n-2,n-1,-1):
        c=r[k]
        if c:
            for t in range(n+1):
                r[k-n+t]=(r[k-n+t]-c*mod[t])%p
    return r[:n]
def primitive_poly(p,n):
    M=p**n-1; fs=factor(M)
    for coeffs in itertools.product(range(p),repeat=n):
        if coeffs[0]==0: continue
        mod=list(coeffs)+[1]
        # check order of x is M via powering
        def pw(e):
            res=[1]+[0]*(n-1); base=[0,1]+[0]*(n-2) if n>1 else [0]
            while e:
                if e&1: res=polymulmod(res,base,mod,p)
                base=polymulmod(base,base,mod,p); e>>=1
            return res
        one=[1]+[0]*(n-1)
        if pw(M)!=one: continue
        if all(pw(M//r)!=one for r in fs): return mod
def singer(Q):
    f=factor(Q); assert len(f)==1; p,e=list(f.items())[0]
    n=3*e; mod=primitive_poly(p,n); M=p**n-1
    # table of w^k as digit vectors
    T=np.zeros((M,n),dtype=np.int64)
    cur=np.zeros(n,dtype=np.int64); cur[0]=1
    modarr=np.array(mod[:n],dtype=np.int64)
    for k in range(M):
        T[k]=cur
        top=cur[n-1]
        cur=np.roll(cur,1); cur[0]=0
        cur=(cur - top*modarr)%p
    N=Q*Q+Q+1
    i=np.arange(N)
    tr=(T[i]+T[(i*Q)%M]+T[(i*Q*Q)%M])%p
    D=np.nonzero(~tr.any(axis=1))[0]
    assert len(D)==Q+1,(len(D),Q)
    return N,sorted(D.tolist())
if __name__=="__main__":
    Q=int(sys.argv[1]); N,D=singer(Q); print(N,D)
