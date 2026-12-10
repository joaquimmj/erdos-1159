# annealed (independent-lines) first moment: max_s [ln C(N,s) + N ln P(1<=Bin(q+1,s/N)<=C)]
from math import lgamma, log, comb, exp
from scipy.stats import binom
import numpy as np
def lfm(q,C,rho=1.0):
    N=q*q+q+1; best=-1e18; bs=None
    for s in range(1, min(N-1,30*q)):
        x=s/N
        # line of plane has q+1 points; thinned: Bin(q+1,rho) points -> load Bin(q+1, rho x)
        P=binom.cdf(C,q+1,rho*x)-binom.cdf(0,q+1,rho*x)
        if P<=0: continue
        v=lgamma(N+1)-lgamma(s+1)-lgamma(N-s+1)+N*log(P)
        if v>best: best=v; bs=s
    return best,bs
for q in [13,17,19,23,31,37,47,61,79,101,151,211,401,1009,10007]:
    row=[]
    Cs=None
    for C in range(3,40):
        v,s=lfm(q,C)
        if v>0: Cs=C; break
    print(q, "annealed threshold C=",Cs, "lnq=%.2f"%log(q), "C/lnq=%.2f"%(Cs/log(q)))
