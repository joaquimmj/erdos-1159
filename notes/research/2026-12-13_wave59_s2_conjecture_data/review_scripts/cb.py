import numpy as np, math
from indep import build
from sympy import Matrix, GF
def rank_p(M,p):
    M=M%p; r=0; R,Cn=M.shape
    for c in range(Cn):
        piv=next((i for i in range(r,R) if M[i,c]),None)
        if piv is None: continue
        M[[r,piv]]=M[[piv,r]]; M[r]=M[r]*pow(int(M[r,c]),p-2,p)%p
        for i in np.nonzero(M[:,c])[0]:
            if i!=r: M[i]=(M[i]-M[i,c]*M[r])%p
        r+=1
    return r
def emin(pts,p):
    e=1
    while True:
        mons=[(a,b,e-a-b) for a in range(e+1) for b in range(e+1-a)]
        if len(mons)>len(pts): return e
        M=np.array([[pow(x,a,p)*pow(y,b,p)*pow(z,c,p)%p for a,b,c in mons] for x,y,z in pts],dtype=np.int64)
        if rank_p(M,p)<len(mons): return e
        e+=1
for p,d in [(13,61),(29,67),(37,201),(31,331),(43,631)]:
    N,pts=build(p); m=N//d
    orb=[pts[i] for i in range(1,N,m)]
    e=emin(orb,p); print(p,d,e,round(math.sqrt(d/3),2),d<=3*e*e,flush=True)
