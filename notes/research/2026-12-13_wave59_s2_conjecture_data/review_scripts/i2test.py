import numpy as np, sys
from pg import plane
rng=np.random.default_rng(int(sys.argv[2]))
p=int(sys.argv[1]); P,M=plane(p); N=len(P)
worst=-1e9; cnt=0
for trial in range(int(sys.argv[3])):
    s0=rng.integers(p+2, 3*p)
    x=np.zeros(N,int); x[rng.choice(N,s0,replace=False)]=1
    y=M@x
    while (y==0).any():
        L=rng.choice(np.where(y==0)[0]); pt=rng.choice(np.where(M[L]==1)[0]); x[pt]=1; y=M@x
    # optionally minimalise randomly
    if rng.random()<0.5:
        for pt in rng.permutation(np.where(x==1)[0]):
            if (y[M[:,pt]==1]>=2).all(): x[pt]=0; y=M@x
    s=x.sum(); d=s-p-1
    if d<2: continue
    T=np.clip(y-2,0,None)
    for P0 in np.where(x==1)[0]:
        through=M[:,P0]==1
        if not (y[through]==1).any(): continue
        lhs=T[~through].sum(); cnt+=1
        r=lhs/(d*(d-1))
        if r>worst: worst=r; info=(s,d,lhs,d*(d-1),y.max(),np.bincount(y).tolist())
print(p,'pairs',cnt,'max rho',worst,info)
