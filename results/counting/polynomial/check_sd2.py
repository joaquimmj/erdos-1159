"""psc_k(f,f') from explore_psc.psc equals sD_k(f)=sum_{|I|=e-k} prod_{i<j in I}(r_i-r_j)^2 for random split monic f over GF(p)."""
import random, itertools
from collections import Counter
from geom import pmul, trim
from explore_psc import psc
rng=random.Random(5); res=Counter()
for p in (13,):
    for it in range(400):
        e=rng.randint(2,8); roots=[rng.randrange(p) for _ in range(e)]
        f=[1]
        for r in roots: f=pmul(f,[(-r)%p,1],p)
        fp=trim([i*f[i]%p for i in range(1,e+1)])
        F=[[c] if c else [] for c in f]; Fp=[[c] if c else [] for c in fp]
        for k in range(0,e-1):
            P_=psc(F,Fp,k,p); val=P_[0] if P_ else 0
            sd=0
            for I in itertools.combinations(range(e),e-k):
                t=1
                for i,j in itertools.combinations(I,2): t=t*(roots[i]-roots[j])**2%p
                sd=(sd+t)%p
            res[(e,k,(val*pow(sd,-1,p)%p) if sd else ("z" if val==0 else "BAD"))]+=1 if True else 0
for k_,v_ in sorted(res.items(),key=str): print(k_,v_)
