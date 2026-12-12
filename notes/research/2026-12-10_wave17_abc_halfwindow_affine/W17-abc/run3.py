from a3 import *
import json
R='/home/user/erdos-1159/notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/'
byp={}
for f in sorted(glob.glob(R+'*.txt')):
    p=int(f.split('PG2_')[1].split('_')[0]); byp.setdefault(p,[]).append(f)
P_of={}
for p in sorted(byp):
    if p>31: continue
    P=points(p); idx={v:i for i,v in enumerate(P)}
    stat=Counter(); Dst=Counter()
    for f in byp[p][:6]:
        S=[]
        for line in open(f):
            if line.startswith('#') or not line.strip(): continue
            v=tuple(int(x)%p for x in line.split())
            # normalise
            for t in (2,1,0):
                if v[t]%p: inv=pow(v[t],p-2,p); v=tuple(x*inv%p for x in v); break
            S.append(idx[v])
        for d,rk,nd,D in analyse(p,S,4,ntang=1,triples=(p<=23)):
            stat[(len(S),d,rk,nd)]+=1
            for x in D:
                if x: Dst[('slackLB',x[0]-x[1],'gapUB',x[2]-x[0])]+=1
                else: Dst['exact4th']+=1
    print(p,'(s,d,rank,deptriples)',dict(stat)); print('   lemmaD4',dict(Dst))
