import json,random,sys,time
from indep import *
D='scratch/atk/W2-pclosed-test/'
rng=random.Random(7)
tot=0;agree=0;dis=[];frame_dep=0
t0=time.time()
for fn,limit in [('m7.jsonl',60),('m11.jsonl',25),('m11n.jsonl',20),('m11n21.jsonl',20),('m13c.jsonl',12)]:
    rows=[json.loads(l) for l in open(D+fn)]
    rng.shuffle(rows)
    for r in rows[:limit]:
        p=r['q']; pts,lines=pg(p); S=r['S']
        b,m,c=info(S,lines)
        if len(S)-p-1>=p: continue
        tg=tangents(S,lines); res=set()
        for (Qi,tl) in rng.sample(tg,min(2,len(tg))):
            A,B=foliation(p,S,pts,lines,Qi,tl,rng); res.add(pclosed(A,B,p)[0])
        tot+=1
        if len(res)>1: frame_dep+=1
        if res=={r['pclosed']}: agree+=1
        else: dis.append((fn,len(S),c,r['pclosed'],res))
    print(fn,tot,agree,len(dis),frame_dep,round(time.time()-t0),flush=True)
print(dis[:10])
