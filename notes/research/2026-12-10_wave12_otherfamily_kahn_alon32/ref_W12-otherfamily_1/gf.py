import random, numpy as np
def factor(n):
    f=[];d=2
    while d*d<=n:
        if n%d==0:
            f.append(d)
            while n%d==0:n//=d
        d+=1
    if n>1:f.append(n)
    return f
def mulmod(a,b,f,p):
    m=len(f)-1
    r=[0]*(2*m-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                r[i+j]=(r[i+j]+x*y)%p
    for k in range(len(r)-1,m-1,-1):
        t=r[k]
        if t:
            for i in range(m+1):
                r[k-m+i]=(r[k-m+i]-t*f[i])%p
    return r[:m]
def powmod(e,f,p):
    m=len(f)-1
    res=[1]+[0]*(m-1); b=[0,1]+[0]*(m-2) if m>1 else [0]
    while e:
        if e&1: res=mulmod(res,b,f,p)
        b=mulmod(b,b,f,p); e>>=1
    return res
def primpoly(p,m,seed=1):
    rnd=random.Random(seed); Q=p**m-1; one=[1]+[0]*(m-1)
    fs=factor(Q)
    while True:
        f=[rnd.randrange(p) for _ in range(m)]+[1]
        if f[0]==0: continue
        if powmod(Q,f,p)!=one: continue
        if all(powmod(Q//r,f,p)!=one for r in fs): return f
def exptable(p,m):
    f=primpoly(p,m); Q=p**m-1
    E=np.zeros((Q,m),dtype=np.int64)
    v=[1]+[0]*(m-1)
    for i in range(Q):
        E[i]=v
        t=v[-1]; v=[0]+v[:-1]
        if t:
            v=[(v[k]-t*f[k])%p for k in range(m)]
    return E
