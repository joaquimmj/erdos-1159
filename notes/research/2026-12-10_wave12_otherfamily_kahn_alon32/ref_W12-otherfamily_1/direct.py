# direct computation in PG(2,q^2) via F_{q^6}; q=p^e
import sys, numpy as np
from gf import exptable
from collections import Counter
def run(p,e):
    q=p**e; m=6*e; Q=p**m-1
    E=exptable(p,m)
    n=q**4+q**2+1; N=q*q+q+1
    i=np.arange(n)
    S=(E[i]+E[(i*q**2)%Q]+E[(i*q**4)%Q])%p
    D=np.nonzero((S==0).all(1))[0]
    assert len(D)==q*q+1
    # PG(2,q) Singer via h=g^{q^3+1}
    c=np.arange(N); h=(q**3+1)
    S2=(E[(h*c)%Q]+E[(h*c*q)%Q]+E[(h*c*q*q)%Q])%p
    DK=np.nonzero((S2==0).all(1))[0]; assert len(DK)==q+1
    Dm=D%N
    F=np.zeros((N,N),dtype=np.int64)  # F[j][c]
    for j in range(N):
        for d in Dm: F[j,(d+j)%N]+=1
    return q,N,F,DK,D
if __name__=="__main__":
    p,e=int(sys.argv[1]),int(sys.argv[2])
    q,N,F,DK,D=run(p,e)
    print("q",q,"distrib line0",Counter(F[0].tolist()), "expected 0:",(q*q+q)//2,"1:",q+1,"2:",(q*q-q)//2)
    print("all patterns same distrib:", len({tuple(sorted(Counter(r.tolist()).items())) for r in F})==1)
    # conic check: for each j, find s with 1-set == 2*(DK+s), 0-set == {a+b, a!=b in DK+s}
    lines=[set(((DK+s)%N).tolist()) for s in range(N)]
    ok=0; used=set()
    for j in range(N):
        one=set(np.nonzero(F[j]==1)[0].tolist()); zero=set(np.nonzero(F[j]==0)[0].tolist())
        found=None
        for s,V in enumerate(lines):
            if one=={(2*a)%N for a in V} and zero=={(a+b)%N for a in V for b in V if a!=b}:
                found=s;break
        if found is not None: ok+=1; used.add(found)
    print("conic model matches",ok,"/",N,"distinct V",len(used))
    np.save(f"F_{q}.npy",F)
