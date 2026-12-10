import sys, math, itertools
from collections import Counter
W='scratch/atk/W15-squareorder/'
def polymulmod(a,b,m,p):
    n=len(m)-1; r=[0]*(2*n)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    for k in range(2*n-1,n-1,-1):
        c=r[k]
        if c:
            for j in range(n+1): r[k-n+j]=(r[k-n+j]-c*m[j])%p
    return r[:n]
def singerD(p,e):
    Q=p**e; n=3*e; N=Q*Q+Q+1; order=p**n-1
    # find primitive poly degree n by search
    fac=[f for f in range(2,order+1) if order%f==0 and all(f%d for d in range(2,int(f**.5)+1))]
    for coeffs in itertools.product(range(p),repeat=n):
        m=list(coeffs)+[1]
        if m[0]==0: continue
        x=[0,1]+[0]*(n-2)
        def pw(b,k):
            r=[1]+[0]*(n-1)
            while k:
                if k&1: r=polymulmod(r,b,m,p)
                b=polymulmod(b,b,m,p); k>>=1
            return r
        if pw(x,order)!=[1]+[0]*(n-1): continue
        if any(pw(x,order//f)==[1]+[0]*(n-1) for f in fac): continue
        break
    # powers
    D=[]; z=[1]+[0]*(n-1)
    def frob(v,k): # v^k
        return pw(v,k)
    for i in range(N):
        a=z; tr=[ (a[j]+frob(a,Q)[j]+frob(a,Q*Q)[j])%p for j in range(n)]
        if not any(tr): D.append(i)
        z=polymulmod(z,x,m,p)
    return D
for Q,p,e,wf,C in [(25,5,2,'wit_Q25_C5_k7_m1.txt',5),(49,7,2,'wit_Q49_C6_k19_m1.txt',6)]:
    N=Q*Q+Q+1
    D=list(map(int,open(W+f'D{Q}.txt').read().split()))
    dif=Counter((a-b)%N for a in D for b in D if a!=b)
    planar=len(D)==Q+1 and all(dif[x]==1 for x in range(1,N))
    S=set(map(int,open(W+wf).read().split()))
    cs=[len(S & {(d+j)%N for d in D}) for j in range(N)]
    print(Q,'planar',planar,'|S|',len(S),'min',min(cs),'max',max(cs),dict(sorted(Counter(cs).items())))
    My=singerD(p,e); assert len(My)==Q+1
    dm=Counter((a-b)%N for a in My for b in My if a!=b); assert all(dm[x]==1 for x in range(1,N))
    Ms=set(My); ok=None
    for t in range(1,N):
        if math.gcd(t,N)!=1: continue
        tD=[t*d%N for d in D]
        for y in My:
            s=(y-tD[0])%N
            if all((v+s)%N in Ms for v in tD): ok=(t,s);break
        if ok: break
    print(' equiv to my Singer set:',ok)
    # also spectrum in my plane by mapping S via i->t*i
    S2={ok[0]*i%N for i in S}
    cs2=[len(S2 & {(d+j)%N for d in My}) for j in range(N)]
    print(' in my plane min',min(cs2),'max',max(cs2))
