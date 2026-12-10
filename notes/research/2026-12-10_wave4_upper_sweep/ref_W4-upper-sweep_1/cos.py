import itertools, sys
from sympy import isprime, factorint, divisors
def mulmod(a,b,f,p):
    # polys as lists of 3 coeffs low->high, f monic cubic x^3 = -(f0+f1x+f2x^2)
    r=[0]*5
    for i in range(3):
        for j in range(3): r[i+j]=(r[i+j]+a[i]*b[j])%p
    for k in (4,3):
        c=r[k]; 
        if c:
            r[k]=0
            for t in range(3): r[k-3+t]=(r[k-3+t]-c*f[t])%p
    return r[:3]
def order_ok(f,p):
    N=p*p+p+1; M=p**3-1
    # check x has order M: x^(M/q) != 1 for primes q|M
    def pw(e):
        res=[1,0,0]; b=[0,1,0]
        while e:
            if e&1: res=mulmod(res,b,f,p)
            b=mulmod(b,b,f,p); e>>=1
        return res
    if pw(M)!=[1,0,0]: return False
    for q in factorint(M):
        if pw(M//q)==[1,0,0]: return False
    return True
def singer(p):
    for f in itertools.product(range(p),repeat=3):
        if f[0]==0: continue
        f=list(f)
        if order_ok(f,p): break
    N=p*p+p+1; D=[]; cur=[1,0,0]
    for i in range(N):
        if cur[2]==0: D.append(i)
        cur=mulmod(cur,[0,1,0],f,p)
    assert len(D)==p+1
    return N,D
for p in [q for q in range(13,152) if isprime(q)]:
    N,D=singer(p)
    # sanity: difference set
    out=[]
    for m in divisors(N):
        if m==1 or m==N: continue
        cnt=[0]*m
        for d in D: cnt[d%m]+=1
        if min(cnt)>=1: out.append((m,max(cnt)))
    best=min(out,key=lambda t:t[1]) if out else None
    print(p,N,factorint(N),"blocking cosets (m,cap):",[t for t in out if t[1]<=8],"best",best,flush=True)
