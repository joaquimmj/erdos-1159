# W13-galois verification script (pure python + sympy-free)
import itertools, sys, random
from fractions import Fraction
def norm(v,p):
    v=[x%p for x in v]
    for x in v:
        if x:
            inv=pow(x,-1,p); return tuple(y*inv%p for y in v)
def pg2(p):
    pts=sorted({norm(v,p) for v in itertools.product(range(p),repeat=3) if any(v)})
    idx={P:i for i,P in enumerate(pts)}
    lines=[[idx[P] for P in pts if sum(a*b for a,b in zip(L,P))%p==0] for L in pts]
    return pts,idx,lines
def rank_mod(rows,ncols,p):
    M=[r[:] for r in rows]; r=0
    for c in range(ncols):
        piv=next((i for i in range(r,len(M)) if M[i][c]%p),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]; inv=pow(M[r][c],-1,p)
        M[r]=[x*inv%p for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]%p:
                f=M[i][c]; M[i]=[(x-f*y)%p for x,y in zip(M[i],M[r])]
        r+=1
    return r
def load(path,p):
    S=[]
    for l in open(path):
        l=l.strip()
        if l and not l.startswith('#'): S.append(norm(map(int,l.split()),p))
    return S
out=[]
if __name__!="__main__": raise SystemExit
# ---- Part 1: rank and p-integrality of A^{-1} n  <=>  A^T n const mod p
for p in [3,5,7,11]:
    pts,idx,lines=pg2(p); N=len(pts)
    A=[[1 if x in set(l) else 0 for x in range(N)] for l in lines]
    rk=rank_mod(A,N,p)
    assert rk==(p*p+p+2)//2, (p,rk)
    # random codewords of C_p (span of lines... as vectors indexed by lines: n = A w mod p)
    ok=True
    for trial in range(20):
        w=[random.randrange(p) for _ in range(N)]
        n=[sum(w[x] for x in l)%p for l in lines]      # n in [0,p-1], n mod p in image of A
        # A^{-1} n = ((p+1) A^T n - sum(n))/(p(p+1)); p-integral iff numerator divisible by p
        ptl=[[] for _ in range(N)]
        for li,l in enumerate(lines):
            for x in l: ptl[x].append(li)
        num=[(p+1)*sum(n[li] for li in ptl[x]) - sum(n) for x in range(N)]
        if any(v%p for v in num): ok=False
    # pseudo example: K = conic minus a line l0 ; w = 1_K + 1/(p+1)
    l0=set(lines[0]); K=[idx[P] for P in pts if (P[0]*P[2]-P[1]*P[1])%p==0 and idx[P] not in l0]
    w=[Fraction(1,p+1)+(1 if x in K else 0) for x in range(N)]
    nps=[sum(w[x] for x in l) for l in lines]
    out.append(f"p={p}: rank_p A={rk}=(p^2+p+2)/2; random C_p codewords p-integral preimage: {ok}; pseudo w=1_K+1/(p+1): line sums integer in [{min(nps)},{max(nps)}], all integer={all(v.denominator==1 for v in nps)}")
# ---- Part 2: Galois-ring Redei identity mod p^2 on real witnesses
def teich(x,p): return pow(x%p,p,p*p)
def W(x,z,p):  # Witt carry: (x^p+z^p-(x+z)^p)/p mod p with reps in [0,p)
    x%=p; z%=p; s=(x+z)%p
    return ((pow(x,p,p**3)+pow(z,p,p**3)-pow(s,p,p**3))//1 % (p*p))//p % p if False else (((teich(x,p)+teich(z,p)-teich(s,p))%(p*p))//p)%p
def polymul(a,b,m):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%m
    return r
for path,p in [("/home/user/erdos-1159/results/q11_cap4.txt",11),("/home/user/erdos-1159/results/q13_cap5.txt",13)]:
    S=load(path,p); U=[(P[1],P[2]) for P in S if P[0]==1]
    m=p*p; good=True; carry_nonzero=0
    for y in range(p):
        Y=teich(y,p)
        # product over points, coefficients low->high in X
        R=[1]
        for (a,b) in U: R=polymul(R,[(teich(a,p)*Y-teich(b,p))%m,1],m)
        # line decomposition
        n={}; D={}
        for (a,b) in U:
            c=(b-a*y)%p; n[c]=n.get(c,0)+1
            D[c]=(D.get(c,0)+W(b,-a*y,p))%p
        R2=[1]
        for c in n:
            wc=teich(c,p)
            f=[1]
            for _ in range(n[c]): f=polymul(f,[(-wc)%m,1],m)
            g=[1]
            for _ in range(n[c]-1): g=polymul(g,[(-wc)%m,1],m)
            # (X-wc)^n - p D (X-wc)^(n-1)   ; note root = wc + p*(-W)?? sign check below
            h=[(f[i]-(p*D[c]*(g[i] if i<len(g) else 0)))%m for i in range(len(f))]
            R2=polymul(R2,h,m)
        R2=R2+[0]*(len(R)-len(R2))
        if R!=R2:
            # try opposite sign
            good=False
        carry_nonzero+=sum(1 for c in D if D[c])
    out.append(f"{path.split('/')[-1]} p={p}: |U|={len(U)}; Teichmuller-Redei mod p^2 == prod_c[(X-w(c))^n_c - p*D_c*(X-w(c))^(n_c-1)] with D_c=sum Witt carries: {good}; #(y,c) with D_c!=0: {carry_nonzero}")
print("\n".join(out))
