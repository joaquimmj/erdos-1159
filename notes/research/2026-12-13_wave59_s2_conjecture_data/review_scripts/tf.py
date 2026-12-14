import sys
from ortools.sat.python import cp_model
from chk import plane
q,t,mode,val,tl=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),float(sys.argv[5])
pts,lines=plane(q); N=len(pts)
m=cp_model.CpModel(); x=[m.NewBoolVar('') for _ in range(N)]
for L in lines:
    m.Add(sum(x[i] for i in L)>=t); m.Add(sum(x[i] for i in L)<=q)
if mode=='eq': m.Add(sum(x)==val)
else: m.Add(sum(x)<=val)
s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=1
r=s.Solve(m); print(q,t,mode,val,s.StatusName(r))
if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    B={i for i in range(N) if s.Value(x[i])}
    ok=all(t<=len(L&B)<=q for L in lines); print('size',len(B),'verified',ok)
