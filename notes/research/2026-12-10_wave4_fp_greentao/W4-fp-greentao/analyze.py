import sys, random, itertools
from collections import Counter

def norm(v,p):
    v=[x%p for x in v]
    for i in (2,1,0):
        if v[i]:
            iv=pow(v[i],p-2,p); return tuple(x*iv%p for x in v)
    raise ValueError
def cross(a,b,p):
    return ((a[1]*b[2]-a[2]*b[1])%p,(a[2]*b[0]-a[0]*b[2])%p,(a[0]*b[1]-a[1]*b[0])%p)

def line_stats(R,p):
    lines=Counter()
    pairs_on={}
    R=list(R)
    for i in range(len(R)):
        for j in range(i+1,len(R)):
            l=norm(cross(R[i],R[j],p),p); lines[l]+=1
    # lines[l] = C(r,2)
    dist=Counter()
    for l,c in lines.items():
        r=int((1+(1+8*c)**0.5)/2+1e-9); dist[r]+=1
    return dist
def defect(dist):
    return sum(c*(r*(r-1)//2) for r,c in dist.items() if r!=3)

def mono(P,p):
    x,y,z=P
    return [x**3,y**3,z**3,x*x*y,x*x*z,y*y*x,y*y*z,z*z*x,z*z*y,x*y*z]
def nullspace(rows,p,ncol=10):
    M=[r[:] for r in rows]; piv=[]; r=0
    for c in range(ncol):
        pr=None
        for i in range(r,len(M)):
            if M[i][c]%p: pr=i;break
        if pr is None: continue
        M[r],M[pr]=M[pr],M[r]; iv=pow(M[r][c],p-2,p)
        M[r]=[x*iv%p for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]%p:
                f=M[i][c]; M[i]=[(a-f*b)%p for a,b in zip(M[i],M[r])]
        piv.append(c); r+=1
        if r==len(M): break
    free=[c for c in range(ncol) if c not in piv]
    basis=[]
    for fc in free:
        v=[0]*ncol; v[fc]=1
        for i,c in enumerate(piv): v[c]=(-M[i][fc])%p
        basis.append(v)
    return basis
def best_cubic(R,p,trials=3000,seed=1):
    rnd=random.Random(seed); R=list(R); V=[mono(P,p) for P in R]
    best=0;bc=None
    for _ in range(trials):
        S=rnd.sample(range(len(R)),9)
        ns=nullspace([V[i][:] for i in S],p)
        for _k in range(min(3,len(ns)) if len(ns)>1 else 1):
            if len(ns)==1: c=ns[0]
            else: c=[sum(rnd.randrange(p)*b[t] for b in ns)%p for t in range(10)]
            cnt=sum(1 for v in V if sum(a*b for a,b in zip(c,v))%p==0)
            if cnt>best: best,bc=cnt,c
    return best,bc
def rank(R,p):
    V=[mono(P,p) for P in R]
    return 10-len(nullspace(V,p))

if __name__=="__main__":
    f=open(sys.argv[1]).read().split('\n')
    hdr=f[0]; p=int(hdr.split()[0].split('=')[1])
    R=[tuple(map(int,l.split())) for l in f[1:] if l.strip()]
    d=line_stats(R,p)
    bc,_=best_cubic(R,p)
    print(hdr, 'm',len(R),'dist',dict(sorted(d.items())),'D',defect(d),'maxOnCubic',bc,'rank',rank(R,p))
