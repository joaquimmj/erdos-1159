from math import lgamma, log, exp
def lb(n,k): return lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)
def hyp(p,C,s):
    N=p*p+p+1;n=p+1
    P=sum(exp(lb(n,x)+lb(N-n,s-x)-lb(N,s)) for x in range(1,C+1))
    return (lb(N,s)+N*log(P))/log(10)
def bino(p,C,s):
    N=p*p+p+1;q=s/N
    P=sum(exp(lb(p+1,x)+x*log(q)+(p+1-x)*log(1-q)) for x in range(1,C+1))
    return (lb(N,s)+N*log(P))/log(10)
pr=[x for x in range(11,300) if all(x%d for d in range(2,int(x**.5)+1))]
for f,name in ((bino,'binom'),(hyp,'hyper')):
  for C in (5,6,7,8):
    row=[]
    for K in (-7,0,5,7):
      ok=[p for p in pr if p>C and f(p,C,2*p+K)>=0]
      # check monotone: any failing prime below last?
      last=max(ok); gaps=[p for p in pr if p<last and p>C and p not in ok]
      row.append(f'K={K}:{last}{"(gaps"+str(gaps)+")" if gaps else ""}')
    print(name,'C',C,' '.join(row),' E(67,71,73 @2p+5)=%.1f %.1f %.1f'%tuple(f(p,C,2*p+5) for p in (67,71,73)))
