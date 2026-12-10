import json,random
from indep import *
D='scratch/atk/W2-pclosed-test/'
rng=random.Random(2)
for fn,p,k in [('A11_cap4_p11.json',11,0),('A11_cap4_p7.json',7,0),('A11_cap4_p5.json',5,0)]:
    S0=json.load(open(D+fn))[k]; pts,lines=pg(p)
    for extra in range(1,p-(len(S0)-p-1)):
        for trial in range(2):
            S=sorted(set(S0)|set(rng.sample([i for i in range(len(pts)) if i not in S0],extra)))
            tg=tangents(S,lines)
            if not tg: continue
            res=set()
            for Qi,tl in rng.sample(tg,min(2,len(tg))):
                A,B=foliation(p,S,pts,lines,Qi,tl,rng); res.add(pclosed(A,B,p)[0])
            print(p,'s',len(S),'d',len(S)-p-1,res,flush=True)
