import sys,time
from ortools.sat.python import cp_model
from ag import ag_lines
from sat_aff import window
from cases import orbit_reps
def run(p,C,rep,tl,workers=2):
    L=ag_lines(p); n=p*p; m=cp_model.CpModel(); x=[m.NewBoolVar(f'x{i}') for i in range(n)]
    for l in L: m.Add(sum(x[i] for i in l)>=1); m.Add(sum(x[i] for i in l)<=C)
    for a in range(p): m.Add(x[a*p+0]==(1 if a in rep else 0))
    m.Add(x[1]==1)
    W=window(p,C); m.Add(sum(x)>=W[0]); m.Add(sum(x)<=W[-1])
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=workers
    r=s.Solve(m); st=s.StatusName(r)
    S=[i for i in range(n) if s.Value(x[i])] if st in('OPTIMAL','FEASIBLE') else None
    return st,S
if __name__=="__main__":
    p=int(sys.argv[1]);C=int(sys.argv[2]);tl=float(sys.argv[3])
    for rep,_ in orbit_reps(p,C):
        t=time.time(); st,S=run(p,C,rep,tl); print(rep,st,round(time.time()-t,1),S,flush=True)
        if S: break
