# Independent moment-augmented Bethe: dual G(t1,t2)=log sum_j binom(k,j)e^{t1 j + t2 j(j-1)/2} - t1 m1 - t2 m2, minimise by damped Newton.
import numpy as np, sys
from math import lgamma, log
def lb(n,k): return lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)
def h(x): return -x*log(x)-(1-x)*log(1-x)
def H2(k,C,m1,m2):
    js=np.arange(1,min(C,k)+1,dtype=float); f=np.stack([js,js*(js-1)/2]); L=np.array([lb(k,int(j)) for j in js]); m=np.array([m1,m2])
    t=np.zeros(2)
    def G(t):
        a=L+t@f; M=a.max(); w=np.exp(a-M); Z=w.sum(); p=w/Z
        g=f@p-m; mu=f@p; Hs=(f*p)@f.T-np.outer(mu,mu); return M+np.log(Z)-t@m, g, Hs
    val,g,Hs=G(t)
    for it in range(500):
        try: d=-np.linalg.solve(Hs+1e-12*np.eye(2),g)
        except Exception: break
        st=1.0
        while st>1e-12:
            nv,ng,nH=G(t+st*d)
            if nv<=val+1e-4*st*(g@d): break
            st/=2
        if st<=1e-12: break
        t=t+st*d; val,g,Hs=nv,ng,nH
        if np.abs(g).max()<1e-11: break
        if np.abs(t).max()>1e4: return -np.inf  # diverging: infeasible
    if np.abs(g).max()>1e-6: return -np.inf
    return val
def S2(q,C,s):
    N=q*q+q+1;k=q+1; return N*(H2(k,C,s*k/N,s*(s-1)/(2*N))-q*h(s/N))
def mx(q,C):
    N=q*q+q+1;best=(-np.inf,None)
    for s in range(q+1,min(N-1,C*(q+1))+1):
        v=S2(q,C,s)
        if v>best[0]: best=(v,s)
    return best
if __name__=='__main__':
    cases=[(5,3),(7,3),(9,3),(11,3),(11,4),(13,4),(16,4),(27,4),(81,4),(41,5),(43,5),(47,5),(163,7),(191,7),(197,7),(461,8),(797,9),(1229,9),(4,3)]
    for q,C in cases:
        v,s=mx(q,C); print(q,C,round(v,1) if np.isfinite(v) else v,s,flush=True)
