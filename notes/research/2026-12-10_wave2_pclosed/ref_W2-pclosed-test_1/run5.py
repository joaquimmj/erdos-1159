import json,random,subprocess,sys
from indep import *
import mk_sing
D='scratch/atk/W2-pclosed-test/'
rng=random.Random(11)
out=[]
for fn,lim in [('r7.jsonl',45),('m7.jsonl',25),('m11.jsonl',8)]:
    rows=[json.loads(l) for l in open(D+fn)]; rng.shuffle(rows); n=0
    for r in rows:
        p=r['q']; S=r['S']; pts,lines=pg(p); b,m,c=info(S,lines)
        if not m or len(S)-p-1>=p: continue
        n+=1
        if n>lim: break
        Qi,tl=rng.choice(tangents(S,lines)); A,B=foliation(p,S,pts,lines,Qi,tl,random.Random(1))
        pc=pclosed(A,B,p)[0]
        open('t.sing','w').write(mk_sing.script(p,S,rng.randrange(1000)))
        o=subprocess.run(['Singular','-q','t.sing'],capture_output=True,text=True,timeout=300).stdout.split()
        vals=[int(x) for x in o if x.lstrip('-').isdigit()]
        vd,npt,nrat,nnr,deg,bad=vals
        tag=''
        if pc and bad>0: tag='P1 VIOLATION'
        if (not pc) and vd==npt and deg==0 and bad==0: tag="R' affine-counterexample?"
        print(fn,p,len(S),'cap',c,'pc',pc,'vdim',vd,'npts',npt,'nonrat',nnr,'degen',deg,'bad',bad,tag,flush=True)
