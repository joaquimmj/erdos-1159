from review2_ind import *
p=137; q=p
for m in (37,73,259):
    _,N,L = profile(p,1,m); mu=(q+1)/m
    Lam=loads(L,[0]); D3=ff(Lam,3)-mu**3; D4=ff(Lam,4)-mu**4
    mu2=2*mu; best=0
    for h in range(1,m):
        Lm=loads(L,[0,h]); best=max(best,abs(ff(Lm,3)-mu2**3))
    print(p,m,round(mu,3),round(D3,4),round(D4,4),"k2 maxD3",round(best,4))
