# Evaluate Hirzebruch defect D_H=t2+3/4 t3-n and the barrier error |w|^2/(n-4*Delta2-4) for incidence structures
# (dual arrangements of point sets), plus a numerical minimisation of G over non-uniform weights.
import sys, json, itertools, numpy as np
from scipy.optimize import minimize
sys.path.insert(0,'scratch/atk/W19-charfilter')
def struct_from_lines(Lsets,S):
    Sset=set(S); pos={s:i for i,s in enumerate(S)}; pts=[]
    for l in Lsets:
        on=[pos[x] for x in l if x in Sset]
        if len(on)>=2: pts.append(on)
    return pts
def stats(n,pts):
    t={}; r2=np.zeros(n); r3=np.zeros(n)
    for on in pts:
        k=len(on); t[k]=t.get(k,0)+1
        for i in on:
            if k==2: r2[i]+=1
            if k==3: r3[i]+=1
    DH=t.get(2,0)+.75*t.get(3,0)-n-sum((k-4)*v for k,v in t.items() if k>4)
    rho=r2+r3/2; w2=((rho-rho.mean())**2).sum(); D2=r2.max()
    err=w2/(n-4*D2-4) if n>4*D2+4 else float('inf')
    return t,DH,D2,w2,err
def Gfun(a,n,pts):
    # min over b in [0,1] of G, all >=3 points blown up, double points not blown
    G=-(a*a).sum()
    for on in pts:
        k=len(on); v=a[on]
        if k==2: G+=v[0]*v[1]
        else:
            Ap=v.sum(); b=min(1,max(0,2-Ap/2))
            G+=0.25*sum((v[i]-v[j])**2 for i,j in itertools.combinations(range(k),2))+(4-k)/4*(v*v).sum()+(b+Ap/2-2)**2
    return G
def minG(n,pts,starts=6,seed=0):
    rng=np.random.default_rng(seed); best=None
    for s in range(starts):
        a0=rng.random(n) if s else np.ones(n)
        r=minimize(lambda a:Gfun(a,n,pts),a0,bounds=[(0,1)]*n,method='L-BFGS-B')
        # normalise by mean^2 to compare with uniform a=1
        val=r.fun/max(1e-9,r.x.mean()**2)
        if best is None or val<best[0]: best=(val,r.fun,r.x.mean())
    return best
if __name__=='__main__':
    from gf import PG
    base='scratch/atk/W19-charfilter/'
    for q in [9,27]:
        G=PG(q); sets=json.load(open(base+f'sets_q{q}.json'))
        seen=set()
        for S in sets:
            n=len(S); pts=struct_from_lines(G.L,S); t,DH,D2,w2,err=stats(n,pts)
            key=(n,tuple(sorted(t.items())))
            if key in seen: continue
            seen.add(key)
            mg=minG(n,pts,starts=3) if n<=60 else None
            print(f"q={q} n={n} t={dict(sorted(t.items()))} D_H={DH:+.2f} Delta2={D2:.0f} |w|^2={w2:.1f} err={err:.2f} barrier_holds={DH>=err} minG/abar^2={mg[0]:.3f}" ,flush=True)
