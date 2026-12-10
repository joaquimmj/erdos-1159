# Exact check of Lemma 1: sum_l (E x_l - Var x_l) = Es - Var s + q (Es)^2/N + sum_l (E x_l - mbar)^2
import numpy as np
from singer import lines
rng=np.random.default_rng(0)
def check_measure(L,N,q,sets,w):
    # finite measure: list of 0/1 vectors with weights w
    X=np.array([v[L].sum(1) for v in sets],float)  # loads per outcome
    s=np.array([v.sum() for v in sets],float)
    w=np.array(w,float); w/=w.sum()
    m=w@X; var=w@(X**2)-m**2; Es=w@s; Vs=w@s**2-Es**2
    mbar=m.mean()
    lhs=(m-var).sum(); rhs=Es-Vs+q*Es**2/N+((m-mbar)**2).sum()
    return lhs,rhs
for p in [5,7,11]:
    L,D=lines(p); N=len(L); q=p
    # random mixture of 6 arbitrary sets
    sets=[(rng.random(N)<rng.uniform(0.05,0.5)).astype(int) for _ in range(6)]
    print(p,"mixture",check_measure(L,N,q,sets,rng.random(6)))
    # translates of a set (Singer-invariant)
    S0=np.zeros(N,int); S0[rng.choice(N,3*p,replace=False)]=1
    sets=[np.roll(S0,t) for t in range(N)]
    print(p,"translates",check_measure(L,N,q,sets,np.ones(N)))
    # DPP exact: random kernel
    A=rng.standard_normal((N,N)); Qm,_=np.linalg.qr(A); ev=rng.uniform(0,1,N)*(rng.random(N)<0.2)
    K=(Qm*ev)@Qm.T
    m=np.array([np.trace(K[np.ix_(l,l)]) for l in L]); var=np.array([np.trace(K[np.ix_(l,l)])-np.sum(K[np.ix_(l,l)]**2) for l in L])
    Es=np.trace(K); Vs=Es-np.sum(K**2)
    print(p,"DPP",(m-var).sum(), Es-Vs+q*Es**2/N+((m-m.mean())**2).sum())
