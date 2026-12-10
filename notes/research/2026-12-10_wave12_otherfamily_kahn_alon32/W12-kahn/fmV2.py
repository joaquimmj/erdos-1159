from math import lgamma
from scipy.stats import binom
import numpy as np
def lb(n,k): return lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)
def logE(q,K,V,rho=1.0):
    N=q*q+q+1; s=np.arange(max(1,q//2), min(N//2,12*q)); x=s/N
    Pf=1-(binom.cdf(K,q+1,rho*x)-binom.cdf(0,q+1,rho*x))
    lcs=np.array([lb(N,int(k)) for k in s])
    # log E[# s-sets with <= V bad lines] ~ max over v<=V
    best=-1e18
    for v in [V]:
        val=lcs+lb(N,v)+v*np.log(Pf)+(N-v)*np.log1p(-Pf)
        best=max(best,val.max())
    return best
def vmin(q,K,rho):
    lo,hi=0,(q*q)//2
    if logE(q,K,0,rho)>=0: return 0
    while hi-lo>1:
        m=(lo+hi)//2
        if logE(q,K,m,rho)>=0: hi=m
        else: lo=m
    return hi
for q,V in [(101,94),(151,145),(211,206)]:
    print(q,"plane: logE[#sets with V=%d bad]=%.1f"%(V,logE(q,5,V)), " thinned0.9 annealed V5min=",vmin(q,5,0.9))
