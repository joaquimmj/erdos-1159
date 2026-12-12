import numpy as np, math, itertools, sys
def isprime(n):
    if n<2: return False
    for d in range(2,int(n**.5)+1):
        if n%d==0: return False
    return True
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def divisors(n):
    ds=[1]
    for q,e in factor(n).items():
        ds=[d*q**k for d in ds for k in range(e+1)]
    return sorted(ds)
def mulx(v,f,p):
    # v=(c0,c1,c2) times x mod x^3 - f2 x^2 - f1 x - f0 ; f=(f0,f1,f2) with x^3 = f0+f1x+f2x^2
    c0,c1,c2=v
    return ((c2*f[0])%p,(c0+c2*f[1])%p,(c1+c2*f[2])%p)
def singer(p):
    N=p*p+p+1
    primes=list(factor(N).keys())
    for f in itertools.product(range(p),repeat=3):
        if f[0]==0: continue
        # irreducible: no root
        if any((r**3 - f[2]*r*r - f[1]*r - f[0])%p==0 for r in range(p)): continue
        # compute powers
        pts=[];v=(1,0,0)
        seq=np.empty((N,3),dtype=np.int64)
        for i in range(N):
            seq[i]=v; v=mulx(v,f,p)
        # x^N should be scalar
        if not (v[1]==0 and v[2]==0): continue
        ok=True
        for q in primes:
            w=seq[N//q]
            if w[1]==0 and w[2]==0: ok=False;break
        if not ok: continue
        D=np.nonzero(seq[:,2]==0)[0]
        assert len(D)==p+1
        return N,D,seq
    raise Exception
if __name__=="__main__":
    p=int(sys.argv[1]); N,D,_=singer(p)
    # check difference set
    diff=np.zeros(N,int)
    for a in D:
        for b in D:
            if a!=b: diff[(a-b)%N]+=1
    print(N,len(D),diff[1:].min(),diff[1:].max())
