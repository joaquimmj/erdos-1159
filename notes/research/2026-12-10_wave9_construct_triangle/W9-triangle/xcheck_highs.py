# independent solver cross-check (HiGHS MILP via scipy) of flag+per-line infeasibility, q=11, s=19 (all t3)
import sys
from hist import build
from flag import tvec
q=11
for s in (18,19):
    for t3 in range(0,40):
        if tvec(q,s,t3) is None: continue
        F,H=build(q,s,t3,None,None,star=False,pairs=False)
        st,sol=F.solve(True,time_limit=300)
        stLP,_=F.solve(False,time_limit=300)
        print('s',s,'t3',t3,'MILP',st,'LP',stLP,flush=True)
