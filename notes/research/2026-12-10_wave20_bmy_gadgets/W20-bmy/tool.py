import itertools, collections, numpy as np
def points(p):
    P=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    return P
_cache={}
def plane(p):
    if p in _cache: return _cache[p]
    P=points(p); A=np.array(P,dtype=np.int64)
    I=(A@A.T)%p==0   # I[l,pt]
    Lines=[np.nonzero(I[l])[0] for l in range(len(P))]
    _cache[p]=(P,I,Lines); return _cache[p]
def det(a,b,c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))
def profile(p,S):
    P,I,L=plane(p); S=sorted(S); m=np.zeros(len(P),bool); m[S]=True
    ld=I[:,m].sum(1)
    t=collections.Counter(ld.tolist())
    return ld,t
def rank_mod(M,p):
    M=M.copy()%p; r=0; rows,cols=M.shape
    for c in range(cols):
        nz=np.nonzero(M[r:,c])[0]
        if len(nz)==0: continue
        k=r+nz[0]
        if k!=r: M[[r,k]]=M[[k,r]]
        M[r]=(M[r]*pow(int(M[r,c]),p-2,p))%p
        col=M[:,c].copy(); col[r]=0
        nzr=np.nonzero(col)[0]
        if len(nzr): M[nzr]=(M[nzr]-np.outer(col[nzr],M[r]))%p
        r+=1
        if r==rows: break
    return r
def lift_test(p,S):
    """first-order lift of the collinearity structure of S (points with integer reps 0..p-1) to Z/p^2.
    returns (n_eq_rows, rankA, rankAb, liftable)"""
    P,I,L=plane(p); S=sorted(S); n=len(S); pos={s:i for i,s in enumerate(S)}; Sset=set(S)
    rows=[]; rhs=[]
    for l in range(len(P)):
        on=[x for x in L[l] if x in Sset]
        if len(on)<3: continue
        # independent equations: triples (on[0],on[1],on[j]) for j>=2
        for j in range(2,len(on)):
            tri=(on[0],on[1],on[j]); vs=[P[x] for x in tri]
            d=det(*vs); assert d%p==0
            coef=np.zeros(3*n,dtype=np.int64)
            for w in range(3):
                for k in range(3):
                    e=[0,0,0]; e[k]=1; args=list(vs); args[w]=e
                    coef[3*pos[tri[w]]+k]+=det(*args)
            rows.append(coef%p); rhs.append((-(d//p))%p)
    if not rows: return 0,0,0,True
    A=np.array(rows); b=np.array(rhs).reshape(-1,1)
    rA=rank_mod(A,p); rAb=rank_mod(np.hstack([A,b]),p)
    return len(rows),rA,rAb,rA==rAb
def Gmin(t,n):
    return t.get(2,0)+0.75*t.get(3,0)-n
