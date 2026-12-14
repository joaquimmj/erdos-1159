import itertools, cmath, collections
from gf import params
def prim(p):
    for g in range(2,p):
        if all(pow(g,(p-1)//f,p)!=1 for f in set(fac(p-1))): return g
def fac(n):
    out=[];d=2
    while d*d<=n:
        while n%d==0: out.append(d); n//=d
        d+=1
    if n>1: out.append(n)
    return out
def run(p,s,t,e,pattern,kappas):
    g=prim(p); lg={pow(g,i,p):i for i in range(p-1)}
    u,v,up,vp=params(s,t)
    chi=lambda a,m: cmath.exp(2j*cmath.pi*(lg[a]*m % e)/e)
    roots={}
    for gam in range(1,p):
        for kap in kappas:
            A=pow(kap,v,p); B=pow(kap,u,p)*pow(gam,vp,p)%p; C=pow(gam,up,p)
            roots[(gam,kap)]=[a for a in range(1,p) if (A*pow(a,t,p)-B*pow(a,s,p)-C)%p==0]
    j=sum(pattern); res={}
    for m in itertools.product(range(e),repeat=j):
        if sum(m)%e: continue
        if all(x==0 for x in m): continue
        T=0; ntup=0
        for gam in range(1,p):
            lists=[]
            for c,jc in enumerate(pattern):
                lists.append(list(itertools.permutations(roots[(gam,kappas[c])],jc)))
            for combo in itertools.product(*lists):
                flat=[a for tup in combo for a in tup]
                val=1
                for a,mm in zip(flat,m): val*=chi(a,mm)
                T+=val; ntup+=1
        res[m]=(abs(T),ntup)
    return res
def predicted(pattern,t,m,e):
    # degenerate iff two full curves, constant a and -a
    if pattern==(t,t):
        a=m[0]
        return all(x==a for x in m[:t]) and all((x+a)%e==0 for x in m[t:]) and a!=0
    return False
for (p,s,t,e,pattern,kap) in [(61,1,2,4,(2,2),[3,7]),(61,1,2,3,(2,2),[1,60]),(73,1,3,3,(3,3),[5,11]),(61,1,2,4,(2,1),[3,7]),(73,2,3,2,(3,3),[2,5])]:
    res=run(p,s,t,e,pattern,kap)
    big={m for m,(T,n) in res.items() if T>p/2}
    pred={m for m in res if predicted(pattern,t,m,e)}
    mx=max(T for m,(T,n) in res.items() if m not in pred)
    print((p,s,t,e,pattern),"big==pred:",big==pred,len(big),len(pred),"max nondeg |T|/sqrt p=%.2f"%(mx/p**0.5), "deg |T|/n:",[round(res[m][0]/res[m][1],4) for m in list(pred)[:3]])
