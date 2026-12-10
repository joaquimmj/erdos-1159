import json,random
from fol import *
q=7; F=Field(q); pts,idx,lines=pg(F); N=len(pts)
ptl=[[li for li,L in enumerate(lines) if i in L] for i in range(N)]
rows=[json.loads(l) for l in open('r7.jsonl')]
agree=dis=0
for r in rows:
    S=set(r['S']); cnt=loads(S,lines)
    rem=[i for i in S if all(cnt[l]>=2 for l in ptl[i])]
    if not rem: continue
    random.seed(len(S)+sum(S))
    order=list(S); random.shuffle(order)
    for i in order:
        if all(cnt[l]>=2 for l in ptl[i]):
            S.remove(i)
            for l in ptl[i]: cnt[l]-=1
    S=sorted(S); aff,vT,vm,d=setup(F,S,pts,lines)
    a,b,w=pcurv(F,vT,vm,d); pc=not w.any()
    if pc==r['pclosed']: agree+=1
    else: dis+=1
print('non-minimal sets: status agrees with a random minimal subset:',agree,'disagree:',dis)
