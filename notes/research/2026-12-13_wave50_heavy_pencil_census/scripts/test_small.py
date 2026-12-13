import numpy as np, itertools, sys, time
from pg import Field, Plane, checker_A, checker_B
# brute-force third check for tiny q
def brute(PL, Sidx):
    F=PL.F; q=PL.q; S=set(int(x) for x in Sidx)
    pts=PL.pts
    def dot(a,b):
        r=0
        for i in range(3): r=int(F.add[r, F.mul[a[i],b[i]]])
        return r
    lines=[[j for j in range(PL.N) if dot(pts[i],pts[j])==0] for i in range(PL.N)]
    ld=[sum(1 for j in L if j in S) for L in lines]
    H={t:[sum(1 for i in range(PL.N) if V in lines[i] and ld[i]>=t) for V in range(PL.N)] for t in (3,4,5)}
    return ld,H
for q in [5,7,9,8,4]:
    F=Field(q); PL=Plane(F)
    rng=np.random.default_rng(q)
    S=rng.choice(PL.N, size=3*q, replace=False)
    ld,HA=checker_A(PL,S,6); HB,bl,mx=checker_B(PL,S,6)
    ld2,H2=brute(PL,S)
    ok=all((HA[t]==HB[t]).all() and (HA[t]==np.array(H2[t])).all() for t in (3,4,5)) and (ld==np.array(ld2)).all()
    print(q, ok, bl, (ld.min()>=1), mx, ld.max())
