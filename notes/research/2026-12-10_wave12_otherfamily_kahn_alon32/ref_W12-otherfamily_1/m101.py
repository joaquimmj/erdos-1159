import numpy as np, sys, random
from gf import exptable
q=int(sys.argv[1]); p=q; E=exptable(p,3); Q=p**3-1; N=q*q+q+1
c=np.arange(N); S=(E[c]+E[(c*q)%Q]+E[(c*q*q)%Q])%p
DK=np.nonzero((S==0).all(1))[0]; assert len(DK)==q+1
ext0=np.zeros(N,bool)
for a in DK:
    for b in DK:
        if a!=b: ext0[(a+b)%N]=True
# line s: z external iff (z - 2s) in ext0  (V=DK+s => V+V = ext0+2s)
# z non-external for line s iff not ext0[(z-2s)%N]
best=None
rng=random.Random(0)
for trial in range(30):
    I=[]; unc=np.ones(N,bool)  # lines s not yet blocked
    while unc.any():
        S_=np.nonzero(unc)[0]
        # score each z: number of uncovered lines s where z non-external
        cand=rng.sample(range(N),400)
        sc=[(~ext0[(z-2*S_)%N]).sum() for z in cand]
        z=cand[int(np.argmax(sc))]; I.append(z); unc[S_[~ext0[(z-2*S_)%N]]]=False
    if best is None or len(I)<len(best): best=I
print(q,"greedy blocking union size t =",len(best))
