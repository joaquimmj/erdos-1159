from math import lgamma, log, exp, comb
def lb(n,k): return lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)
def law(k,C,m):
    js=range(1,C+1)
    def P(t):
        a=[lb(k,j)+t*j for j in js]; M=max(a); w=[exp(v-M) for v in a]; Z=sum(w); return [v/Z for v in w]
    lo,hi=-200,200
    for _ in range(200):
        mid=(lo+hi)/2; mm=sum(p*j for p,j in zip(P(mid),js))
        lo,hi=(mid,hi) if mm<m else (lo,mid)
    return dict(zip(js,P((lo+hi)/2)))
def falling(n,r):
    v=1
    for i in range(r): v*=(n-i)
    return v
def mu(k,law,x,d):
    Er=lambda r: sum(p*falling(j,r)/falling(k,r) for j,p in law.items())
    return sum(comb(d,r)*(-x)**(d-r)*Er(r) for r in range(d+1))/(x*(1-x))**(d/2)
def lPGL3(q): return 3*log(q)+log(q**3-1)+log(q**2-1)
for q,C,s in [(9,4,18),(27,4,54),(81,4,162),(243,4,486),(11,4,21),(1229,9,4915)]:
    N=q*q+q+1;k=q+1;x=s/N;L=law(k,C,k*x)
    m2,m4=mu(k,L,x,2),mu(k,L,x,4); nu4=(x*(1-x)**4+(1-x)*x**4)/(x*(1-x))**2
    ntri=N*(N-1)*(N-q-1)/6
    sub = lPGL3(q)-lPGL3(3)+13*log(abs(m4*nu4)) if q in (9,27,81,243) else float('nan')
    print(q,C,s,'rho=%.5f q|rho|=%.3f mu4=%.2e nu4=%.1f  Sigma6=%.4g  log|subplane term|=%.1f'%(m2,q*abs(m2),m4,nu4,ntri*m2**3,sub))
print('--- Hesse AG(2,3) loop: 12 lines deg 3 (mu3), 9 points deg 4 (nu4); count ~ |PGL(3,q)|/216 (Hesse group order 216)')
for q,C,s in [(27,4,54),(81,4,162),(243,4,486)]:
    N=q*q+q+1;k=q+1;x=s/N;L=law(k,C,k*x); m3=mu(k,L,x,3); nu4=(x*(1-x)**4+(1-x)*x**4)/(x*(1-x))**2
    print(q,'mu3=%.3e'%m3,'log|term|=%.1f'%(lPGL3(q)-log(216)+12*log(abs(m3))+9*log(nu4)))
