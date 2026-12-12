from core import *
import sys,time
for p in [int(a) for a in sys.argv[1].split(',')]:
    P=Plane(p); rng=np.random.default_rng(1); t=time.time()
    for cap in range(6,40):
        ok=False
        for _ in range(2):
            r=greedy_complete(P,np.zeros(p*p,bool),set(),cap,rng)
            if r is not None: ok=True;break
        if ok: print(p,'greedy cap',cap,cap_of(P,*r),'e ln p=%.1f'%(np.e*np.log(p)),round(time.time()-t),flush=True);break
