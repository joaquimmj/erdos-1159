import itertools, random
from fractions import Fraction
random.seed(1)
def norm(v,p):
    v=[x%p for x in v]
    for x in v:
        if x:
            i=pow(x,-1,p); return tuple(y*i%p for y in v)
def pg2(p):
    pts=sorted({norm(v,p) for v in itertools.product(range(p),repeat=3) if any(v)})
    idx={P:i for i,P in enumerate(pts)}
    lines=[[idx[P] for P in pts if sum(a*b for a,b in zip(L,P))%p==0] for L in pts]
    return pts,idx,lines
def preimage(n,lines,N,q):
    ptl=[[] for _ in range(N)]
    for li,l in enumerate(lines):
        for x in l: ptl[x].append(li)
    s=sum(n)
    return [Fraction((q+1)*sum(n[li] for li in ptl[x]) - s, q*(q+1)) for x in range(N)]
for p in [3,5,7]:
    pts,idx,lines=pg2(p); N=len(pts)
    ptl=[[] for _ in range(N)]
    for li,l in enumerate(lines):
        for x in l: ptl[x].append(li)
    # verify A^{-1} formula
    w=[random.randrange(-5,6) for _ in range(N)]
    n=[sum(w[x] for x in l) for l in lines]
    assert preimage(n,lines,N,p)==[Fraction(v) for v in w]
    bad_a=bad_c=0; cnt=[0,0,0,0]
    for t in range(3000):
        mode=t%3
        if mode==0: n=[random.randrange(-20,20) for _ in range(N)]
        else:
            w=[random.randrange(-5,6) for _ in range(N)]
            n=[sum(w[x] for x in l)+p*random.randrange(-3,4) for l in lines]
            if mode==2:
                # fix sum mod p+1 by adding p*k to one entry: p*k ≡ -s mod p+1 -> k ≡ s (since p≡-1)
                s=sum(n); n[0]+=p*(s%(p+1))
        AT=[sum(n[li] for li in ptl[x]) for x in range(N)]
        condp = len({v%p for v in AT})==1
        pre=preimage(n,lines,N,p)
        pint = all(v.denominator%p for v in pre)
        zint = all(v.denominator==1 for v in pre)
        condz = condp and sum(n)%(p+1)==0
        if pint!=condp: bad_a+=1
        if zint!=condz: bad_c+=1
        cnt[2*condp+zint]+=1
    print(f"p={p}: Thm1(a) mismatches {bad_a}, Thm1(c) mismatches {bad_c}, counts(condp,zint)={cnt}")
# Theorem 3 factorization with independent conventions: U = affine pts z=1 -> (x,y)
def teich(x,p): return pow(x%p,p,p*p)
def Wc(x,z,p): return (((pow(x%p,p)+pow(z%p,p)-pow((x+z)%p,p))//p)%p)  # classical carry with reps
def pm(a,b,m):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%m
    return r
def checkU(U,p):
    m=p*p; ok=True; nz=0
    for y in range(p):
        Y=teich(y,p); R=[1]
        for (a,b) in U: R=pm(R,[(teich(a,p)*Y-teich(b,p))%m,1],m)
        n={};D={}
        for (a,b) in U:
            c=(b-a*y)%p; n[c]=n.get(c,0)+1; D[c]=(D.get(c,0)+Wc(b,(-a*y)%p,p))%p
        R2=[1]
        for c in n:
            wc=teich(c,p); f=[1]; g=[1]
            for _ in range(n[c]): f=pm(f,[(-wc)%m,1],m)
            for _ in range(n[c]-1): g=pm(g,[(-wc)%m,1],m)
            g=g+[0]
            R2=pm(R2,[(f[i]-p*D[c]*g[i])%m for i in range(len(f))],m)
        ok &= (R==R2); nz+=sum(1 for c in D if D[c])
    return ok,nz
def load(path,p):
    return [norm(map(int,l.split()),p) for l in open(path) if l.strip() and not l.startswith('#')]
import sys
for path,p in [("/home/user/erdos-1159/results/q11_cap4.txt",11),("/home/user/erdos-1159/results/q13_cap5.txt",13)]:
    S=load(path,p)
    pts,idx,lines=pg2(p)
    Si={idx[P] for P in S}
    mx=max(len(Si&set(l)) for l in lines); mn=min(len(Si&set(l)) for l in lines)
    U1=[(P[1],P[2]) for P in S if P[0]==1]
    U2=[(P[0]*pow(P[2],-1,p)%p,P[1]*pow(P[2],-1,p)%p) for P in S if P[2]]
    print(path.split('/')[-1],"|S|",len(S),"line range",mn,mx,"conv1",len(U1),checkU(U1,p),"conv2",len(U2),checkU(U2,p))
for p in [5,7]:
    for t in range(20):
        U=random.sample([(a,b) for a in range(p) for b in range(p)],random.randrange(1,2*p))
        assert checkU(U,p)[0]
print("random U factorization ok")
