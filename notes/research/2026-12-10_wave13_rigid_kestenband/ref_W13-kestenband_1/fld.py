# independent model: full log table of F_{p^n}, n=6e
import numpy as np, itertools, random
from sympy import factorint
def pp(q):
    f=factorint(q); (p,e),=f.items(); return p,e
def find_prim(p,n,seed):
    M=p**n-1; rng=random.Random(seed)
    while True:
        f=[rng.randrange(p) for _ in range(n)]
        if f[0]==0: continue
        # build antilog by stepping x; f = coefficients of x^n = -(f0+f1x+..)? use x^n = sum c_i x^i
        c=np.array(f,dtype=np.int64)
        v=np.zeros(n,dtype=np.int64); v[0]=1
        pw=p**np.arange(n)
        codes=np.empty(M,dtype=np.int64)
        ok=True
        for k in range(M):
            code=int(v@pw)
            if k>0 and code==1: ok=False;break
            codes[k]=code
            top=v[-1]; v=np.roll(v,1); v[0]=0; v=(v+top*c)%p
        if ok and int(v@pw)==1: return codes
def model(q,seed=7):
    p,e=pp(q); n=6*e; codes=find_prim(p,n,seed); M=p**n-1
    pw=p**np.arange(n)
    dig=(codes[:,None]//pw[None,:])%p
    N=q**4+q**2+1; m=q*q+q+1
    k=np.arange(N)
    def add(*idx):
        return sum(dig[i] for i in idx)%p
    T=add(k, (k*q*q)%M, (k*q**4)%M)
    D=np.nonzero(~T.any(axis=1))[0]
    # beta=omega^{q^3+1}; Tr_{q^3/q}(beta^i)
    i=np.arange(m); b=(i*(q**3+1))%M
    T3=add(b,(b*q)%M,(b*q*q)%M)
    Dp=np.nonzero(~T3.any(axis=1))[0]
    assert len(D)==q*q+1 and len(Dp)==q+1
    return N,m,D,Dp
