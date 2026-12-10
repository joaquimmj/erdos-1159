import numpy as np, sys, itertools, random
def load(fn):
    pts=[]
    for line in open(fn):
        if line.startswith('#') or not line.strip(): continue
        pts.append(tuple(int(t) for t in line.split()))
    return pts
def check_cap(pts,p):
    P=np.array(pts)
    loads=[]
    # all lines
    lines=[]
    for a in range(p):
        for b in range(p): lines.append((a,b,1))
    for a in range(p): lines.append((a,1,0))
    lines.append((1,0,0))
    L=np.array(lines)
    inc=(P@L.T)%p==0
    ld=inc.sum(0)
    return ld.min(),ld.max(),len(pts)
def monos(P,deg,p):
    ex=[(i,j,deg-i-j) for i in range(deg+1) for j in range(deg+1-i)]
    M=np.array([[pow(int(x),i,p)*pow(int(y),j,p)*pow(int(z),k,p)%p for (i,j,k) in ex] for (x,y,z) in P],dtype=np.int64)
    return M
def nullvec(A,p):
    # kernel of A (rows) mod p; return one nonzero vector if 1-dim
    A=A.copy()%p; r,c=A.shape; piv=[];row=0
    for col in range(c):
        pr=None
        for i in range(row,r):
            if A[i,col]%p: pr=i;break
        if pr is None: continue
        A[[row,pr]]=A[[pr,row]]
        inv=pow(int(A[row,col]),p-2,p); A[row]=A[row]*inv%p
        for i in range(r):
            if i!=row and A[i,col]: A[i]=(A[i]-A[i,col]*A[row])%p
        piv.append(col); row+=1
        if row==r: break
    free=[j for j in range(c) if j not in piv]
    if len(free)!=1: return None
    f=free[0]; v=np.zeros(c,dtype=np.int64); v[f]=1
    for i,pc in enumerate(piv): v[pc]=(-A[i,f])%p
    return v
def ransac(pts,p,deg,trials,seed=1):
    rng=random.Random(seed); M=monos(pts,deg,p); n=M.shape[1]; best=0; bv=None
    for t in range(trials):
        idx=rng.sample(range(len(pts)),n-1)
        v=nullvec(M[idx],p)
        if v is None: continue
        cnt=int(((M@v)%p==0).sum())
        if cnt>best: best,bv=cnt,v
    return best,bv
if __name__=='__main__':
    fn,p=sys.argv[1],int(sys.argv[2])
    pts=load(fn); print(fn,check_cap(pts,p))
    for deg,tr in [(2,20000),(3,20000),(4,10000)]:
        b,v=ransac(pts,p,deg,tr); print('deg',deg,'max on curve (ransac)',b)
    # random baseline: random sets of same size
    for s in range(3):
        rng=random.Random(100+s)
        allp=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
        R=rng.sample(allp,len(pts))
        print('random baseline', [ransac(R,p,d,5000,seed=s)[0] for d in (2,3,4)])
