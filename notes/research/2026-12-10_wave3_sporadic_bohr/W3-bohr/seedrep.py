from core import *
import sys,time
p=int(sys.argv[1]); trials=int(sys.argv[2]); seed=int(sys.argv[3]); rs=[int(a) for a in sys.argv[4].split(',')]
P=Plane(p); rng=np.random.default_rng(seed)
def first_cap(mask,inf,lo,hi,reps=1):
    for cap in range(lo,hi+1):
        for _ in range(reps):
            r=greedy_complete(P,mask,inf,cap,rng)
            if r is not None: return cap,r
    return None,None
t=time.time()
bc,_=first_cap(np.zeros(p*p,bool),set(),4,60,reps=3)
print('greedy baseline',p,bc,round(time.time()-t,1),flush=True)
for r in rs:
    bestr=None
    for t in range(trials):
        G=[(int(rng.integers(p)),int(rng.integers(1,p))) for _ in range(r)]
        R=P.rho(G); Rs=np.sort(R)
        for lam in [1,2,3,4,6]:
            T=int(Rs[min(int(lam*p),p*p-1)])
            m=R<=T
            L=P.loads(m,set()); mx=int(L.max())
            hi = bc if bestr is None else bestr[0]-1
            if mx>hi: continue
            c,res=first_cap(m,set(),mx,hi)
            if c is not None and (bestr is None or c<bestr[0]):
                mk,inf=res
                bestr=(c,G,T,lam,int(m.sum()),int(mk.sum()),len(inf))
    print('r',r,bestr,flush=True)
