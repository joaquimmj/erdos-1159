from math import gcd,ceil,log
def phi(n): return sum(1 for k in range(1,n+1) if gcd(k,n)==1)
def Phi(K):
    if K<1: return 0
    return 2+2*sum(phi(n) for n in range(2,K+1))
def LB(p,r,E=0):
    best=10**9
    for T in range(0,p//2+1):
        # directions forced: n with 2nT+1+E<p and n^2<p (n<=K)
        K=0
        while (K+1)**2<p and 2*(K+1)*T+1+E<p: K+=1
        d=Phi(K)
        B=p*p/ceil(p/(T+1))**r
        l=ceil(B/(2*T+1))
        best=min(best,max(d,l))
    return best
for p in [31,53,101,199,307,499,1009,10007,100003,10**6+3]:
    print(p,[LB(p,r) for r in [2,3,4,6,8]], round(p**0.5,1))
