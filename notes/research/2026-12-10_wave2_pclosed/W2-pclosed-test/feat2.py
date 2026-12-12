import json,sys
from eig import *
from collections import Counter
# features: number of singular points (k>=2) with zero linear part; k=2 with det=0; rich with c=0
res=Counter()
for fn in sys.argv[2:]:
    q=int(sys.argv[1]); F=Field(q); pts,idx,lines=pg(F)
    for l in open(fn):
        r=json.loads(l)
        if r['q']!=q: continue
        out,d=eigdata(F,r['S'],pts,lines)
        z3=0; z2=0; deg2=0
        for k,a,b,J in out:
            if k>=3 and all(x==0 for x in J): z3+=1
            if k==2 and all(x==0 for x in J): z2+=1
            if k==2:
                det=int(F.ADD[F.MUL[J[0],J[3]],F.NEG[F.MUL[J[1],J[2]]]])
                if det==0: deg2+=1
        key=(q,r['maxload'],r['s'],r['pclosed'],'z3>0' if z3 else 'z3=0','z2>0' if z2 else 'z2=0')
        res[key]+=1
for k,v in sorted(res.items(),key=str): print(k,v)
