from gf import GF
import collections, math, random
def run(p,r,s,t,e,kappas,seed=1):
    F=GF(p,r); q=F.q; n=F.n
    # curve C_kappa: y^s = kappa x^t ; enumerate in log coords: s*ly = lk + t*lx
    S0=set()
    for lk in kappas:
        for lx in range(n):
            # solve s*ly = lk + t*lx mod n
            rhs=(lk+t*lx)%n
            for ly in range(n):
                if (s*ly-rhs)%n==0:
                    S0.add((F.exp[lx],F.exp[ly]))
    # restrict to classes: keep points whose param class mod e in chosen set (here whole curves if e==1)
    mu=len(S0)/n
    load=collections.Counter()
    for (x,y) in S0:
        for al in range(1,q):
            be=F.add(y,F.neg(F.mul(al,x)))
            if be: load[(al,be)]+=1
    hist=collections.Counter(load.values()); hist[0]=n*n-len(load)
    out=[]
    for j in (2,3):
        Mj=sum(c*math.perm(l,j) for l,c in hist.items())/n**2
        out.append((j,Mj,math.sqrt(q)*abs(Mj/mu**j-1)/t**j))
    return mu,out
for (p,r,s,t,ks) in [(5,4,1,3,(0,7)),(5,4,2,3,(0,1)),(7,3,1,4,(0,5))]:
    mu,out=run(p,r,s,t,1,ks)
    print(p**r,(s,t),'mu=',mu,[(j,round(M,4),round(err,4)) for j,M,err in out])
