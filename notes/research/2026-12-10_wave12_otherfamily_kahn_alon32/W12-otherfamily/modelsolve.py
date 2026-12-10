import sys, numpy as np
from ortools.sat.python import cp_model
from conicmodel import build
def solve(M, minsize, tl=120, fix0=True):
    n=M.shape[1]
    md=cp_model.CpModel(); x=[md.NewBoolVar("") for i in range(n)]
    cap=md.NewIntVar(1,2*n,"cap")
    for L in range(M.shape[0]):
        e=sum(int(M[L,i])*x[i] for i in range(n) if M[L,i])
        md.Add(e>=1); md.Add(e<=cap)
    if fix0: md.Add(x[0]==1)
    md.Minimize(sum(x) if minsize else cap*10000+sum(x))
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=2
    r=s.Solve(md)
    return s.StatusName(r), s.Value(cap), sum(s.Value(v) for v in x), s.BestObjectiveBound()
if __name__=="__main__":
    for q in map(int,sys.argv[1:]):
        pts,lines,M,prod=build(q)
        print(q,"minsize",solve(M,True),"mincap",solve(M,False),flush=True)
