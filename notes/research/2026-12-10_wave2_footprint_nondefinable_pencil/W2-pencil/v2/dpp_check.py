# Singer-invariant projection DPPs on PG(2,p): per-line PB parameters = eigenvalues of K restricted to a line.
# Theory (variance identity + invariance): sigma = sum lambda^2 = m/(q+1) + q m^2/(q+1)^2 on EVERY line.
import numpy as np
from singer import lines
rng=np.random.default_rng(1)
for p in [13,31]:
    L,D=lines(p); N=len(L); q=p
    n=np.arange(N)
    for kind in ["random","interval","D-aligned"]:
        k=int(round(1.0*np.log(q)*N/(q+1)))  # mean load ~ ln q
        if kind=="random": A=rng.choice(N,k,replace=False)
        elif kind=="interval": A=np.arange(k)
        else:
            # characters where |sum_{d in D} w^{a d}| is largest is impossible (all = sqrt q); take multiples of D
            A=np.unique((D[:,None]*np.arange(1,N)[None,:]%N).ravel())[:k]
        F=np.exp(2j*np.pi*np.outer(n,A)/N)/np.sqrt(N)
        K=F@F.conj().T
        l=L[0]; Kl=K[np.ix_(l,l)]
        lam=np.linalg.eigvalsh(Kl).real
        m=lam.sum(); sig=(lam**2).sum()
        print(p,kind,"k=",k,"m=%.4f"%m,"sigma=%.5f"%sig,"theory=%.5f"%(m/(q+1)+q*m*m/(q+1)**2),"lam_max=%.4f"%lam.max(),
              "P0=%.4g e^-m=%.4g"%(np.prod(1-lam),np.exp(-m)))
