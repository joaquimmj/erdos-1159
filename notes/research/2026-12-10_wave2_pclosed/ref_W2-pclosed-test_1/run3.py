import sys,random,time
sys.path.insert(0,'scratch/atk/W2-pclosed-test')
import fol, fam
from indep import *
rng=random.Random(3)
for p in map(int,sys.argv[1:]):
    F=fol.Field(p); _,idx,_=fol.pg(F)
    pts,lines=pg(p)
    fams=[('projtri',fam.projtri(p,F,idx))]+[(f'meg{t}',fam.megyesi(p,t,F,idx)) for t in (3,4,5,6) if (p-1)%t==0]
    for name,S in fams:
        b,m,c=info(S,lines); d=len(S)-p-1
        if d>=p: print(p,name,'skip d>=p'); continue
        tg=tangents(S,lines); res=set(); t0=time.time()
        for (Qi,tl) in rng.sample(tg,min(2,len(tg))):
            A,B=foliation(p,S,pts,lines,Qi,tl,rng); res.add(pclosed(A,B,p)[0])
        print(p,name,len(S),d,'cap',c,'min',m,'pc',res,round(time.time()-t0,1),flush=True)
