import numpy as np,ev,seeds,sys,time
p=int(sys.argv[1]); rng=np.random.default_rng(7)
t0=time.time()
def rep(name,X,Y):
    s=ev.stats(p,X,Y)
    C,n=ev.mincap(p,X,Y,Cmax=16) if s['mx']<16 else (None,None)
    print(f"p={p} {name:22s} n0={s['n']:5d} max0={s['mx']:3d} empty0={s['empty']:6d} -> cap {C} size {n}  t={time.time()-t0:.0f}s",flush=True)
rep('empty',[],[])
rep('random lam=1',*np.nonzero(rng.random((p,p))<1/p))
for k in [1,2,3]: rep(f'conics k={k}',*seeds.conics(p,k,rng))
for w in [1,2]: rep(f'hyp-interval w={w}',*seeds.hyper_interval(p,w))
for T in [int(np.sqrt(2*p)),int(np.sqrt(4*p))]: rep(f'sq-region T={T}',*seeds.sq_region(p,T))
rep('floor-par w=1',*seeds.floor_par(p,1,a=1.0))
rep('mix T=1',*seeds.mix(p,1))
