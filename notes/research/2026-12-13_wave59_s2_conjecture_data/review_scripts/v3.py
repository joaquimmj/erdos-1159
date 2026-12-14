import sys,time
from ortools.sat.python import cp_model
def run(p,C,k,tl=60):
    M=cp_model.CpModel()
    X=[[M.NewBoolVar(f"x{a}_{b}") for b in range(p)] for a in range(p)]
    for a in range(p): M.AddExactlyOne(X[a])
    M.Add(X[0][0]==1)
    d=[M.NewBoolVar(f"d{m}") for m in range(p)]
    M.Add(d[0]==1); M.Add(d[1]==1); M.Add(sum(d)>=k)
    for m in range(p):
        for v in range(p):
            lits=[X[a][(m*a+v)%p] for a in range(p)]
            M.Add(sum(lits)<=C)
            M.Add(sum(lits)==1).OnlyEnforceIf(d[m])
    S=cp_model.CpSolver(); S.parameters.num_workers=1; S.parameters.max_time_in_seconds=tl
    t=time.time(); r=S.Solve(M)
    res=S.StatusName(r)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        f=[next(b for b in range(p) if S.Value(X[a][b])) for a in range(p)]
        # independent check
        from collections import Counter
        cap=0;bij=[]
        for m in range(p):
            L=Counter((f[a]-m*a)%p for a in range(p)); cap=max(cap,max(L.values()))
            if len(L)==p: bij.append(m)
        res+=f" cap={cap} bij={bij}"
    print(p,C,k,res,round(time.time()-t,1),flush=True)
for (p,C,k) in [(11,3,2),(11,4,3),(11,5,4),(11,6,5),(11,6,4),(13,3,3),(13,4,3),(13,5,4),(13,6,4),(13,3,2),(17,3,3),(23,5,4),(23,3,2)]:
    run(p,C,k)
