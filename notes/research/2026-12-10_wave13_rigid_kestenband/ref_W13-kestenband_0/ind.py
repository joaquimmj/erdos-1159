import itertools,sys
def run(p):
    q=p; n=6
    # find primitive poly degree 6 over F_p by brute force
    N=q**6-1
    def mulmod(a,b,f):
        r=[0]*(2*n-1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
        for d in range(2*n-2,n-1,-1):
            c=r[d]
            if c:
                for k in range(n): r[d-n+k]=(r[d-n+k]-c*f[k])%p
                r[d]=0
        return tuple(r[:n])
    import random
    while True:
        f=[random.randrange(p) for _ in range(n)]
        if f[0]==0: continue
        x=(0,1,0,0,0,0); cur=(1,0,0,0,0,0); seen={}
        ok=True; pw=[]
        for k in range(N):
            if cur in seen: ok=False;break
            seen[cur]=k; pw.append(cur); cur=mulmod(cur,x,f)
        if ok and cur==(1,0,0,0,0,0): break
    log=seen
    def add(a,b): return tuple((u+v)%p for u,v in zip(a,b))
    v=q**4+q**2+1; m=q*q+q+1
    def T(k):
        s=pw[k%N]; s=add(s,pw[(k*q*q)%N]); s=add(s,pw[(k*q**4)%N]); return s
    D=[k for k in range(v) if T(k)==(0,)*6]
    # PG(2,q): beta=w^(q^3+1); Tr_{q3/q}(beta^j)=0
    def Tr3(j):
        e=(j*(q**3+1))%N
        s=pw[e]; s=add(s,pw[(e*q)%N]); s=add(s,pw[(e*q*q)%N]); return s
    D3=[j for j in range(m) if Tr3(j)==(0,)*6]
    assert len(D)==q*q+1 and len(D3)==q+1
    lines3=[frozenset((d+a)%m for d in D3) for a in range(m)]
    bad=0
    for a in range(v):
        cnt=[0]*m
        for d in D: cnt[(d+a)%v%m]+=1
        C=[P for P in range(m) if cnt[P]==1]
        if q%2:
            if len(C)!=q+1 or any(len(L&set(C))>2 for L in lines3): bad+=1;continue
            for P in range(m):
                if cnt[P]==1: continue
                nt=sum(1 for L in lines3 if P in L and len(L&set(C))==1)
                if not ((cnt[P]==0 and nt==2) or (cnt[P]==2 and nt==0)): bad+=1;break
    print(p,len(D),"bad lines",bad)
for p in map(int,sys.argv[1:]): run(p)
