# annealed minimal number of violated lines for cap K: smallest V with max_s log E[#(s-sets with exactly V bad lines)] >= 0
from math import lgamma, log
from scipy.stats import binom
import numpy as np
def lb(n,k): return lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)
def vmin(q,K):
    N=q*q+q+1
    s=np.arange(max(1,q//2), min(N//2,12*q))
    x=s/N
    Pf=1-(binom.cdf(K,q+1,x)-binom.cdf(0,q+1,x))
    lcs=np.array([lb(N,int(k)) for k in s])
    lo,hi=0,N
    def ok(V):
        v=lcs+lb(N,V)+V*np.log(Pf)+(N-V)*np.log1p(-Pf)
        return v.max()>=0
    # find min V with ok (monotone in V for V below mean)
    if ok(0): return 0
    lo,hi=0,N//2
    while hi-lo>1:
        m=(lo+hi)//2
        if ok(m): hi=m
        else: lo=m
    return hi
for q in [31,61,101,151,211,401,1009,3001]:
    v5=vmin(q,5); v6=vmin(q,6)
    print(q, "V5=",v5,"V5/q=%.2f"%(v5/q),"V5/N=%.4f"%(v5/(q*q)), " V6=",v6,"V6/q=%.2f"%(v6/q))
