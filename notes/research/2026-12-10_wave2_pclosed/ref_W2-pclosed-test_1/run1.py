import json,random,sys
from indep import *
def test(p,S,ntr=4,seed=1):
    pts,lines=pg(p); rng=random.Random(seed)
    b,m,c=info(S,lines); s=len(S); d=s-p-1
    tg=tangents(S,lines); res=set()
    for (Qi,tl) in rng.sample(tg,min(ntr,len(tg))):
        A,B=foliation(p,S,pts,lines,Qi,tl,rng)
        res.add(pclosed(A,B,p)[0])
    return dict(p=p,s=s,d=d,blocking=b,minimal=m,cap=c,pc=res)
D='scratch/atk/W2-pclosed-test/'
for fn,p in [('A11_cap4_p5.json',5),('A11_cap4_p7.json',7),('A11_cap4_p11.json',11)]:
    for S in json.load(open(D+fn)): print(fn,test(p,S))
