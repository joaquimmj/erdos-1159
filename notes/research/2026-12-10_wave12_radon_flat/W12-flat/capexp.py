import numpy as np, walk, sys, time, json
p=int(sys.argv[1]); Cs=[int(a) for a in sys.argv[2].split(',')]; tl=float(sys.argv[3])
for C in Cs:
  for c in [0.5*(C+1)+0.5]:
    for seed in [0]:
        t=time.time()
        P,x,steps=walk.walk(p,c,lo=1.0,hi=float(C),seed=seed)
        nf=int(((x>0)&(x<1)).sum())
        S,st=walk.finish_cpsat(P,x,timelimit=tl,Cmax=C)
        if S is not None:
            Li=P.int_loads(S); r=dict(p=p,C=C,c=c,seed=seed,frac=nf,ok=True,size=len(S),mn=int(Li.min()),mx=int(Li.max()),st=str(st),t=round(time.time()-t,1))
        else: r=dict(p=p,C=C,c=c,seed=seed,frac=nf,ok=False,st=str(st),t=round(time.time()-t,1))
        print(json.dumps(r),flush=True)
