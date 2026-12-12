import sys, numpy as np
from ortools.sat.python import cp_model
for q in map(int,sys.argv[1:]):
    m=np.load(f"cyc_m_{q}.npy"); n=len(m)
    for mode in ("size","cap"):
        md=cp_model.CpModel(); x=[md.NewBoolVar("") for _ in range(n)]
        cap=md.NewIntVar(1,40,"cap")
        for s in range(n):
            e=sum(int(m[(i-s)%n])*x[i] for i in range(n) if m[(i-s)%n])
            md.Add(e>=1); md.Add(e<=cap)
        md.Add(x[0]==1)
        md.Minimize(sum(x) if mode=="size" else cap)
        S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=240; S.parameters.num_workers=2
        r=S.Solve(md)
        print(q,mode,S.StatusName(r),"obj",S.ObjectiveValue(),"bound",S.BestObjectiveBound(),flush=True)
