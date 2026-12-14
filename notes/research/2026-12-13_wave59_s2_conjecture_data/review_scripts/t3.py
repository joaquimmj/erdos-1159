# Is p special for M_3 on non-witness sets? random sets (and grid subsets) of PG(2,p), C<p.
import numpy as np, random, sys
from ind import rank_mod
from sympy import primerange
random.seed(7)
def lines(p):
    return np.array([(1,y,z) for y in range(p) for z in range(p)]+[(0,1,z) for z in range(p)]+[(0,0,1)],dtype=np.int64)
res={}
for p,trials in [(7,1500),(11,1500),(13,800)]:
    L=lines(p); pts=L.copy()  # same normal form set for points
    ctrl=[l for l in primerange(p//2+1,2*p+1) if l!=p]
    hitp=0; hitc=0.0; n_used=0; ex=None
    for t in range(trials):
        s=random.randint(7,2*p)
        if t%2: # affine grid-ish: random subset of A x B
            A=random.sample(range(p),random.randint(3,p-1)); B=random.sample(range(p),random.randint(3,p-1))
            cand=[(1,a,b) for a in A for b in B]; S=np.array(random.sample(cand,min(s,len(cand))))
        else:
            S=pts[random.sample(range(len(pts)),s)]
        I=((L@S.T)%p==0); ld=I.sum(1)
        if ld.max()>=p: continue
        M=I[ld>=3].astype(np.int64)
        if len(M)==0: continue
        n_used+=1
        rq=rank_mod(M,1000003)
        dp=rq-rank_mod(M,p)
        ctr=[l for l in ctrl if l>ld.max()]
        if dp>0:
            hitp+=1
            if ex is None: ex=(S.tolist(),dp)
        if ctr: hitc+=sum(rq-rank_mod(M,l)>0 for l in ctr)/len(ctr)
    print(p,'sets',n_used,'delta_p>0:',hitp,'expected from controls:',round(hitc,2),'example',ex,flush=True)
