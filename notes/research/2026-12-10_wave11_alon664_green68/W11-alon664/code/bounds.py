# Evaluate the rigorous union bounds of Theorem 1 (Alon-type thinning) and Theorem 2 (k-fold relabelled planes).
from math import lgamma, log, exp, comb
def lbinom(n,k): return lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)
def lbeta_bound(q,s):
    # log of  (s/n)^{q+1} + (q+1)(1-theta)^{q+1},  theta = prod_{j<q}(n-s-j)/(n-j) (exact)
    n=q*q+q+1
    lt=sum(log((n-s-j)/(n-j)) for j in range(q))
    th=exp(lt)
    a=(q+1)*log(s/n); b=log(q+1)+(q+1)*log1m(th)
    m=max(a,b); return m+log(exp(a-m)+exp(b-m))
def log1m(x):
    from math import log1p
    return log1p(-x)
def kfold_logP(q,C,k):
    # log of sum_{s=q+1}^{Cq} binom(n,s) beta(s)^{k-1}
    n=q*q+q+1; best=-1e300; tot=None
    terms=[lbinom(n,s)+(k-1)*lbeta_bound(q,s) for s in range(q+1,C*q+1)]
    m=max(terms); return m+log(sum(exp(t-m) for t in terms))
def min_k(q,C):
    lo,hi=2,10**9
    if kfold_logP(q,C,hi)>=0: return None
    while lo<hi:
        mid=(lo+hi)//2
        if kfold_logP(q,C,mid)<log(0.01): hi=mid
        else: lo=mid+1
    return lo
if __name__=="__main__":
    for q in [101,1009,10007,100003]:
        row=[]
        for C in [2,3,4,5,6,8]:
            if C*q>q*q/2: continue
            row.append((C,min_k(q,C)))
        print("q=",q," (C, k needed so that P(exists cap-<=C common blocking set)<0.01):",row, " ln q=%.2f"%log(q))
