# C threshold: (a) union bound N(pe+po)<1 ; (b) lopsided-Shearer on K_{N,N} = Harris: (1-pe)^N + (1-po)^N > 1
from math import lgamma, log, exp, log1p
import numpy as np
def tails(k,x,C):
    lp=lambda j: lgamma(k+1)-lgamma(j+1)-lgamma(k-j+1)+j*log(x)+(k-j)*log1p(-x)
    pe=exp(k*log1p(-x)); po=sum(exp(lp(j)) for j in range(C+1,min(k,C+80)+1)); return pe,po
def thr(q):
    N=q*q+q+1;k=q+1;out=[]
    for crit in ('ub','harris'):
        for C in range(1,k+1):
            ok=False
            for t in np.linspace(0.3,4*log(N),1500):
                x=t/q
                if x>=1: break
                pe,po=tails(k,x,C)
                if crit=='ub': ok = N*(pe+po)<1
                else: ok = exp(N*log1p(-pe))+exp(N*log1p(-po) if po<1 else -1e9) > 1
                if ok: break
            if ok: out.append(C); break
    return out
for q in [7,11,13,27,61,101,211,461,1229,4099,10007]:
    a,b=thr(q); print(q,'C_UB',a,'C_lopsided',b, 'ratio ln q: %.2f %.2f'%(a/log(q),b/log(q)),flush=True)
