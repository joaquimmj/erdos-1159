import numpy as np,ev,fam,sys,time
p=int(sys.argv[1]); lam=float(sys.argv[2]); trials=int(sys.argv[3])
rng=np.random.default_rng(p)
best=None
for t in range(trials):
    th=rng.random()*np.pi; eta=np.exp(rng.normal()*0.3); sh=rng.random()
    X,Y=fam.rounded_lattice(p,lam,th,eta,sh,off=rng.random(2))
    s=ev.stats(p,X,Y)
    key=(s['empty'],s['mx'])
    if best is None or key<best[0]: best=(key,(th,eta,sh),s['n'])
# compare random sets
rs=[]
for t in range(trials):
    M=rng.random((p,p))<lam/p; X,Y=np.nonzero(M); s=ev.stats(p,X,Y); rs.append((s['empty'],s['mx']))
print(p,lam,'RL best (empty,max)',best[0],'n',best[1:],'| random best',min(rs),'random mean empty',np.mean([r[0] for r in rs]))
