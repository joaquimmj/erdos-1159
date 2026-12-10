"""Exact implementation of the Theorem-1 finishing procedure (pessimistic estimator, forbidden full lines),
plus the guaranteed threshold e_max(k,q) from the condition Phi_0 <= floor((q+1)/2)."""
import sys, math, numpy as np
sys.path.insert(0,'/tmp/claude-0/s/421344227245/scratchpad/atk/B03')
from finish import plane

def Phi0(q,e,k):
    N=q*q+q+1; q0=(q+1)//2; p=1.0/(q+1-q0)
    return (N-e)*math.comb(e,k)*p**k + e*(math.comb(e-1,k)*p**k + math.comb(e-1,k-1)*p**(k-1))

def emax(q,k):
    q0=(q+1)//2; e=0
    while e<q*q+q+1 and Phi0(q,e+1,k)<=q0: e+=1
    return e

def g(x,R,p,k,sure):
    # E[C(x+sure+Bin(R,p),k)] = sum_t C(x+sure, k-t) C(R,t) p^t
    y=x+sure
    return sum(math.comb(y,k-t)*math.comb(R,t)*p**t for t in range(0,k+1))

def run(L,E,k):
    N,qp1=L.shape; q=qp1-1; q0=(q+1)//2; p=1.0/(q+1-q0)
    PL=[[] for _ in range(N)]
    for l in range(N):
        for P in L[l]: PL[P].append(l)
    PL=np.array(PL)
    x=np.zeros(N,int); inE=np.zeros(N,bool); inE[E]=True
    unproc=inE.copy(); nun=len(E)
    T=[]; maxfull=0
    for l in E:
        unproc[l]=False; nun-=1
        if x[l]>0: continue
        best=None
        for P in L[l]:
            ls=PL[P]
            if (x[ls]>=k).any(): continue
            sc=0.0
            for m in ls:
                if m==l: continue
                sure=1 if unproc[m] else 0
                R=nun-(1 if unproc[m] else 0)
                sc+=g(x[m]+1,R,p,k,sure)-g(x[m],R,p,k,sure)
            if best is None or sc<best[0]: best=(sc,P)
        if best is None: return False,T,maxfull
        T.append(best[1]); x[PL[best[1]]]+=1
        maxfull=max(maxfull,int((x>=k).sum()))
    assert x.max()<=k and (x[E]>=1).all()
    return True,T,maxfull

if __name__=="__main__":
    for q in [7,13,31,101,1009,10007]:
        print(q,[ (k,emax(q,k)) for k in range(2,9)],flush=True)
    rng=np.random.default_rng(1)
    for q in [13,31]:
        L=plane(q); N=L.shape[0]
        for k in [3,4,5]:
            em=emax(q,k)
            for e in sorted(set([max(em,1),2*max(em,1),q,2*q,4*q])):
                succ=0; mf=0
                for trial in range(5):
                    E=rng.choice(N,size=min(e,N),replace=False)
                    ok,T,maxfull=run(L,E,k); succ+=ok; mf=max(mf,maxfull)
                print(f"q={q} k={k} guaranteed e<= {em}; e={e}: success {succ}/5, max #full lines seen {mf}",flush=True)
