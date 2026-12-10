# Numerical checks of P1 (dual equivalence incl. shift lambda), P3' (p v = A A^T v - (sum v) j; mod-p lifts = A m + t j),
# shift invariant t for line+arc pseudo-examples, P4 (variance rigidity) on real sets.
import numpy as np, json, random
from fractions import Fraction
from plane import pg2, norm
def inc(p):
    pts,idx,lines=pg2(p); n=len(pts); A=np.zeros((n,n),dtype=np.int64)
    for L,l in enumerate(lines): A[L,l]=1
    return pts,idx,lines,A
def load_txt(path,p,idx):
    S=[]
    for line in open(path):
        line=line.strip()
        if line and not line.startswith('#'): S.append(idx[norm(list(map(int,line.split())),p)])
    return S
for p,path in [(7,'/home/user/erdos-1159/results/q7_cap4.txt'),(11,'/home/user/erdos-1159/results/q11_cap4.txt'),(13,'/home/user/erdos-1159/results/q13_cap5.txt'),(17,'/home/user/erdos-1159/results/q17_cap5.txt')]:
    pts,idx,lines,A=inc(p); n=len(pts); q=p; J=np.ones((n,n),dtype=np.int64); j=np.ones(n,dtype=np.int64)
    assert (A.T@A==q*np.eye(n,dtype=np.int64)+J).all()
    # inverse formula: q*A^{-1}*(q+1) = (q+1)A^T - J
    Ainv_num=(q+1)*A.T-J
    assert (Ainv_num@A==q*(q+1)*np.eye(n,dtype=np.int64)).all()
    # identity p v = A A^T v - (sum v) j
    for _ in range(5):
        v=np.array([random.randint(-5,5) for _ in range(n)])
        assert (p*v==A@(A.T@v)-v.sum()*j).all()
    S=load_txt(path,p,idx); g=np.zeros(n,dtype=np.int64); g[S]=1; f=A@g
    s=len(S); pts_sum=A.T@f
    assert set(pts_sum.tolist())=={s,s+q}
    assert f.sum()==s*(q+1) and (f*f).sum()==s*(s+q)
    E=int((g*(g-1)).sum()); C=int(f.max())
    M=int(g.sum()); var=q*E+M*M-((C+1)*(q+1)-q)*M+C*n
    # shift lambda test: f+lam gives point sums {s+lam(q+1), s+lam(q+1)+q}
    lam=2; ps=A.T@(f+lam); T=[x for x in range(n) if ps[x]==ps.max()]
    rec=(Ainv_num@(f+lam))//(q*(q+1))  # A^{-1}(f+lam) = 1_S + lam/(q+1) not integral -> check rational
    print(f"p={p} real |S|={s} C={C} loads ok; moments ok; variance slack={var} (<=0 required)")
    # pseudo example: line l0 + arc K (conic) ; small lift and shift t
    l0=lines[0]
    # conic x^2 - e y^2 = z^2-type: use x*z = y^2
    K=[idx[P] for P in pts if (P[0]*P[2]-P[1]*P[1])%p==0 and idx[P] not in l0]
    U=sorted(set(l0)|set(K)); gU=np.zeros(n,dtype=np.int64); gU[U]=1; fU=A@gU
    lift=np.where(fU>p,fU-p,fU)
    rng=(int(lift.min()),int(lift.max()))
    t=None
    # solve lift = A m + t j with m integer: A^{-1}(lift - t j) integral for t mod (q+1)
    for tt in range(q+1):
        num=Ainv_num@(lift-tt*j)
        if (num%(q*(q+1))==0).all(): t=tt; break
    print(f"   pseudo line+conic: lift range {rng}, lift mod p in code (pencil sums const mod p: {len(set((A.T@lift%p).tolist()))==1}), sum mod (p+1) = {int(lift.sum())%(p+1)}, shift t = {t}")
