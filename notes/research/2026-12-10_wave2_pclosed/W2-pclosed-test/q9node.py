import json
from eig import *
q=9; F=Field(q); pts,idx,lines=pg(F)
rows=[json.loads(l) for l in open('r9.jsonl')]
seen=set()
for r in rows:
    if r['s'] in seen: continue
    seen.add(r['s'])
    out,d=eigdata(F,r['S'],pts,lines)
    C=Counter()
    for k,a,b,J in out:
        if k==2:
            # eigenvalues: roots of x^2 - tr x + det in F_9
            tr=int(F.ADD[J[0],J[3]]); de=int(F.ADD[F.MUL[J[0],J[3]],F.NEG[F.MUL[J[1],J[2]]]])
            roots=[x for x in range(q) if int(F.ADD[F.ADD[F.MUL[x,x],F.NEG[F.MUL[tr,x]]],de])==0]
            if len(roots)==1: roots=roots*2
            l1,l2=roots
            if l1==0 or l2==0: C['degenerate']+=1; continue
            rat=int(F.MUL[l2,F.INV[l1]])
            C['ratio in F_3' if F.frob(rat)==rat else 'ratio NOT in F_3']+=1
    print('q=9 s=',r['s'],'pclosed',r['pclosed'],dict(C))
