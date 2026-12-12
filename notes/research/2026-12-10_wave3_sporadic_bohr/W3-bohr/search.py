from core import *
import sys,time,json
p=int(sys.argv[1]); trials=int(sys.argv[2]); seed=int(sys.argv[3])
P=Plane(p); rng=np.random.default_rng(seed)
def best_cap(mask,inf,lo,hi):
    best=None
    for cap in range(lo,hi+1):
        r=greedy_complete(P,mask,inf,cap,rng)
        if r is not None: return cap,r
    return None,None
res=[]
# baseline
bc,_=best_cap(np.zeros(p*p,bool),set(),4,40)
print('greedy baseline',p,bc,flush=True)
for r in [2,3,4,5,6,8,10]:
    bestr=None
    for t in range(trials):
        G=[(int(rng.integers(p)),int(rng.integers(p))) for _ in range(r)]
        G=[g for g in G if g!=(0,0)]
        R=P.rho(G)
        for lam in [0.5,1,2,3]:
            # choose T so that |B| ~ lam*p
            T=int(np.searchsorted(np.sort(R),lam*p))
            T=int(np.sort(R)[min(int(lam*p),p*p-1)])
            m=R<=T
            for useinf in [0,1]:
                inf={dir_of_gamma(p,a,b) for a,b in G} if useinf else set()
                L=P.loads(m,inf); mx=max(L.max(),len(inf))
                hi = bc if bestr is None else bestr[0]-1
                if mx>hi: continue
                c,_=best_cap(m,inf,mx,hi)
                if c is not None and (bestr is None or c<bestr[0]):
                    bestr=(c,G,T,lam,useinf,int(m.sum()))
    print('r',r,bestr,flush=True)
