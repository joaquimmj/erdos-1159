from math import lgamma, log
from scipy.stats import binom
import numpy as np
def thr(q,rho):
    N=q*q+q+1
    s=np.arange(1,min(N-1,25*q)); x=s/N
    lc=np.array([lgamma(N+1)-lgamma(k+1)-lgamma(N-k+1) for k in s])
    for C in range(2,40):
        # thinned line: size Bin(q+1,rho); load ~ Bin(q+1, rho*x) exactly (each incidence kept w.p. rho, point in S w.p. x)
        P=binom.cdf(C,q+1,rho*x)-binom.cdf(0,q+1,rho*x)
        with np.errstate(divide='ignore'): v=lc+N*np.log(P)
        if v.max()>0: return C
for q in [31,61,101,151,211,307,401]:
    print(q, [thr(q,r) for r in (1.0,0.9,0.5)])
