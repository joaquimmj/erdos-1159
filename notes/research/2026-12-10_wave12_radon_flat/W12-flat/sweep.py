import numpy as np, walk, sys, time, json
out=[]
for p in [int(a) for a in sys.argv[1].split(',')]:
    for c in [float(a) for a in sys.argv[2].split(',')]:
        t=time.time()
        P,x,steps=walk.walk(p,c,hi=3*c+2,seed=1)
        N=P.N; L=P.loads(x)
        alive=(x>0)&(x<1)
        tight=int(((L<=1.05)).sum())
        r=dict(p=p,c=c,N=N,ones=int((x==1).sum()),frac=int(alive.sum()),fracmass=round(float(x[alive].sum()),1),
               tight_lo=tight,tau=round(tight/N,4),c_over_q=round(c/p,4),maxL=round(float(L.max()),2),t=round(time.time()-t,1))
        print(json.dumps(r),flush=True); out.append(r)
