# check Theorem B statements (ii),(iv), pigeonhole size bound, on random instances
from core import *
import itertools
rng=np.random.default_rng(5)
bad=0;tests=0
for p in [7,11,13,17,19,23,29,31]:
    P=Plane(p)
    for t in range(150):
        r=int(rng.integers(1,6))
        G=[(int(rng.integers(p)),int(rng.integers(p))) for _ in range(r)]
        G=[g for g in G if g!=(0,0)] or [(1,0)]
        r=len(G)
        T=int(rng.integers(0,(p-1)//2))
        R=P.rho(G); m=R<=T; Bs=int(m.sum())
        tests+=1
        # pigeonhole size bound
        if Bs < p*p/ -(-p//(T+1))**r - 1e-9: bad+=1; print('size',p,G,T)
        L=P.loads(m,set())
        # level lines of gamma: at most 2T+1 nonempty
        for a,b in G:
            d=dir_of_gamma(p,a,b)
            if (L[d]>0).sum()>2*T+1: bad+=1; print('lev',p,G,T)
        # (ii): random c
        for _ in range(20):
            c=rng.integers(-3,4,size=r); n=int(np.abs(c).sum())
            u=(sum(int(ci)*a for ci,(a,b) in zip(c,G))%p, sum(int(ci)*b for ci,(a,b) in zip(c,G))%p)
            if n==0 or u==(0,0): continue
            d=dir_of_gamma(p,*u)
            if (L[d]>0).sum()>min(p,2*n*T+1): bad+=1; print('ii',p,G,T,c)
print('tests',tests,'violations',bad)
