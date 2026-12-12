import sys, time
from ortools.sat.python import cp_model
from plane import pg2
p=int(sys.argv[1]); C=int(sys.argv[2]); mode=sys.argv[3]; tl=float(sys.argv[4])
lo,hi={'signed':(-3,3),'multi':(0,C),'set':(0,1)}[mode]
pts,idx,lines=pg2(p); n=len(pts)
m=cp_model.CpModel()
g=[m.NewIntVar(lo,hi,f"g{i}") for i in range(n)]
for l in lines:
    m.Add(sum(g[i] for i in l)>=1); m.Add(sum(g[i] for i in l)<=C)
# symmetry break: point 0 value fixed? skip
s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=2
t=time.time(); r=s.Solve(m)
st=s.StatusName(r); out=None
if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    v=[s.Value(x) for x in g]; out={k:v.count(k) for k in set(v)}
    loads=[sum(v[i] for i in l) for l in lines]; out=(out,{k:loads.count(k) for k in set(loads)})
    open(f"sol_{mode}_p{p}_C{C}.txt","w").write(" ".join(map(str,v)))
print(mode,p,C,st,round(time.time()-t,1),out,flush=True)
