from ind import *
import json
D='../../../../notes/research/2026-12-13_wave45_q7_core_extraction/out/'
q=7; pts,idx,lines=plane(q)
vc={56:0,42:1,21:2,14:3,35:4,28:5,7:6}
for sh in ('U3','U2'):
  for l in open(D+f'mus_q7_{sh}.jsonl'):
    e=json.loads(l); labs=set(e['labels'])
    els=sorted(int(x[3:]) for x in labs if x.startswith('EL:'))
    vs=[vc[j] for j in els if j in vc]
    a,b=vs[0],vs[1] if len(vs)>1 else None
    if b is None: print(sh,e['seed'],'only one vertical EL',els); continue
    units=[(a,0,1),(a,1,1),(b,0,1)]
    _,_,R=rows(q,sh,units); R=[r for r in R if r[0] in labs or r[0].startswith('SB') or r[0][:3] in ('LB:','UB:')]
    ok,_=solve(len(pts),R); print(sh,e['seed'],'EL',els,'valid units',units,'SAT' if ok else 'UNSAT',flush=True)
