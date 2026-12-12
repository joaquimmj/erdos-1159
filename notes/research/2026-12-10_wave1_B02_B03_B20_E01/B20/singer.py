import numpy as np, itertools, sys
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def primepow(Q):
    f=factor(Q); assert len(f)==1; (p,e),=f.items(); return p,e
def polymulmod(a,b,f,p):
    # a,b lists length k (coeffs low->high), f monic length k+1
    k=len(f)-1
    r=[0]*(2*k-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                r[i+j]=(r[i+j]+x*y)%p
    for d in range(2*k-2,k-1,-1):
        c=r[d]
        if c:
            for j in range(k+1):
                r[d-k+j]=(r[d-k+j]-c*f[j])%p
    return r[:k]
def polypow(a,n,f,p):
    k=len(f)-1; res=[1]+[0]*(k-1); b=a[:]
    while n:
        if n&1: res=polymulmod(res,b,f,p)
        b=polymulmod(b,b,f,p); n>>=1
    return res
def is_primitive(f,p):
    k=len(f)-1; order=p**k-1
    x=[0,1]+[0]*(k-2) if k>1 else [0]
    one=[1]+[0]*(k-1)
    if polypow(x,order,f,p)!=one: return False
    for r in factor(order):
        if polypow(x,order//r,f,p)==one: return False
    return True
def find_primitive(p,k,seed=0):
    rng=np.random.default_rng(seed)
    while True:
        f=[int(c) for c in rng.integers(0,p,k)]+[1]
        if f[0]==0: continue
        if is_primitive(f,p): return f
def singer(Q):
    p,e=primepow(Q); k=3*e; N=Q*Q+Q+1
    f=find_primitive(p,k)
    # powers of x: iterate multiply by x
    V=np.zeros((N,k),dtype=np.int64)
    v=np.zeros(k,dtype=np.int64); v[0]=1
    fa=np.array(f[:k],dtype=np.int64)
    for i in range(N):
        V[i]=v
        top=v[k-1]
        v=np.roll(v,1); v[0]=0
        if top: v=(v-top*fa)%p
    # Frobenius matrix x->x^p on basis x^j
    xpow=[polypow([0,1]+[0]*(k-2),p*j,f,p) for j in range(k)]
    F=np.array(xpow,dtype=np.int64).T  # column j = image of x^j
    Fe=np.linalg.matrix_power(F,1)  # careful mod p
    def mpow(M,n):
        R=np.eye(k,dtype=np.int64)
        for _ in range(n): R=(R@M)%p
        return R
    Fe=mpow(F,e); T=(np.eye(k,dtype=np.int64)+Fe+mpow(Fe,2))%p
    tr=(V@T.T)%p
    D=np.nonzero(~tr.any(axis=1))[0]
    assert len(D)==Q+1, (len(D),Q+1)
    return N,D
if __name__=="__main__":
    Q=int(sys.argv[1]); N,D=singer(Q)
    # verify difference set
    diffs=np.zeros(N,dtype=int)
    for a in D:
        diffs[(a-D)%N]+=1
    assert diffs[0]==Q+1 and (diffs[1:]==1).all()
    print(Q,N,list(D))
