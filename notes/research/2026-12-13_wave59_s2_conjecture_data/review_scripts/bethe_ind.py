# Independent uniform Bethe entropy via convex duality (scipy-free): H_C(m) = min_theta [log sum_j binom(k,j) e^{theta j} - theta m]
import sys
from math import lgamma, log, exp
def lb(n,k): return lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)
def h(x): return -x*log(x)-(1-x)*log(1-x)
def HC(k,C,m):
    Cm=min(C,k)
    if m<=1 or m>=Cm: return float('-inf') if (m<1 or m>Cm) else None
    js=range(1,Cm+1); L=[lb(k,j) for j in js]
    def F(t):
        a=[l+t*j for l,j in zip(L,js)]; M=max(a); return M+log(sum(exp(v-M) for v in a))-t*m
    # golden section on convex F
    lo,hi=-300.0,300.0
    for _ in range(300):
        a=lo+(hi-lo)*0.382; b=lo+(hi-lo)*0.618
        if F(a)<F(b): hi=b
        else: lo=a
    return F((lo+hi)/2)
def SB(q,C,s):
    N=q*q+q+1;k=q+1;x=s/N;v=HC(k,C,k*x)
    if v is None: v=-1e18
    return N*(v-q*h(x))
def mx(q,C):
    N=q*q+q+1; best=(-1e300,0)
    for s in range(q+1, min(N-1,C*(q+1))+1):
        v=SB(q,C,s)
        if v>best[0]: best=(v,s)
    return best
if __name__=='__main__':
    for q,C in [(13,4),(81,4),(243,4),(1229,9),(9,4),(11,4),(27,4)]:
        print(q,C,mx(q,C),flush=True)
