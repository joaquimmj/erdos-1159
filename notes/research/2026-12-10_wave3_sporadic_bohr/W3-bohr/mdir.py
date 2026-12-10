# m-direction sets B={x: w_j.x in A_j}, A_j random of density rho; pure + forced points at infinity
from core import *
import sys
p=int(sys.argv[1]); P=Plane(p); rng=np.random.default_rng(7)
for m in [3,4,6,8,12]:
    best=None
    for t in range(40):
        W=[(int(rng.integers(p)),int(rng.integers(1,p))) for _ in range(m)]
        for rho in [0.3,0.4,0.5,0.6,0.7,0.8]:
            mask=np.ones(p*p,bool)
            for a,b in W:
                A=rng.random(p)<rho; A[0]=True
                mask&=A[(a*P.X+b*P.Y)%p]
            L=P.loads(mask,set())
            inf={d for d in range(p+1) if (L[d]==0).any()}
            L=P.loads(mask,inf); c=max(int(L.max()),len(inf))
            if best is None or c<best[0]: best=(c,rho,len(inf),int(mask.sum()))
    print(p,'m',m,best,flush=True)
