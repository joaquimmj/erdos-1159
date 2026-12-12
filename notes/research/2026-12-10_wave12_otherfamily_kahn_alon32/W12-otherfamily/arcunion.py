import sys, pickle, numpy as np
from ortools.sat.python import cp_model
from arcs import getD
def solve(q, C=None, minsize=False, tl=60):
    m,one,E=pickle.load(open(f"m_{q}.pkl","rb"))
    n1=len(m)
    md=cp_model.CpModel(); x=[md.NewBoolVar(f"x{i}") for i in range(n1)]
    cap=md.NewIntVar(1,2*n1,"cap")
    for g in range(n1):
        expr=sum(int(m[(i-g)%n1])*x[i] for i in range(n1) if m[(i-g)%n1])
        md.Add(expr>=1); md.Add(expr<=cap)
    md.Add(x[0]==1)
    if C is not None: md.Add(cap<=C)
    if minsize: md.Minimize(sum(x))
    else: md.Minimize(cap*1000+sum(x))
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=2
    r=s.Solve(md)
    I=[i for i in range(n1) if s.Value(x[i])]
    return s.StatusName(r), s.Value(cap), len(I), I
if __name__=="__main__":
    for q in map(int,sys.argv[1:]):
        import arcs, subprocess
        print(q, "mincap:", solve(q)[:3], "minsize:", solve(q,minsize=True)[:3], flush=True)
