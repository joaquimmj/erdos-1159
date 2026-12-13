import numpy as np, itertools, sys
p=int(sys.argv[1]); d=int(sys.argv[2]); k=int(sys.argv[3])
pts=[(a,b) for a in range(p) for b in range(p)]
dirs=[(1,m) for m in range(p)]+[(0,1)]
# affine lines: for direction v, lines {x: n.x=c}, n normal
def normal(v): return (-v[1]%p, v[0])
lines=[]
for v in dirs:
    n=normal(v)
    for c in range(p): lines.append([i for i,(a,b) in enumerate(pts) if (n[0]*a+n[1]*b)%p==c])
L=np.zeros((len(lines),p*p),dtype=np.int32)
for j,l in enumerate(lines): L[j,l]=1
worst=None; viol=0; cnt=0
rng=np.random.default_rng(1)
for miss in itertools.combinations(range(p+1),k):
    # basis: constant + for each missing dir v_i, indicator of lines n_i.x=c, c=1..p-1
    B=[np.ones(p*p,dtype=np.int64)]
    for i in miss:
        n=normal(dirs[i])
        for c in range(1,p):
            B.append(np.array([1 if (n[0]*a+n[1]*b)%p==c else 0 for a,b in pts]))
    B=np.array(B)  # dim x 25
    dim=len(B)
    # enumerate all coefficient vectors in chunks
    total=d**dim
    if total>3_000_000: 
        coeffs=rng.integers(0,d,size=(200000,dim))
    else:
        coeffs=np.array(list(itertools.product(range(d),repeat=dim)),dtype=np.int64)
    W=(coeffs@B)%d
    supp=(W!=0).astype(np.int32)
    sz=supp.sum(1)
    cap=(supp@L.T).max(1)
    nz=sz>0
    lhs=(p-1)**2
    rhs=k*(cap-1)*(p-1)+(2**k-k-1)*sz
    bad=nz&(lhs>rhs)
    viol+=int(bad.sum()); cnt+=int(nz.sum())
    # also minimal cap among nonzero
    mc=cap[nz].min()
    if worst is None or mc<worst[0]: worst=(mc,miss,int(sz[nz][cap[nz]==mc].min()))
    break_after=False
print(f"p={p} d={d} k={k}: nonzero w checked {cnt}, Lemma R violations {viol}, min line-cap over nonzero w {worst}")
