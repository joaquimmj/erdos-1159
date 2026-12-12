# exact min number t of Kestenband arcs whose union blocks PG(2,q^2), and min cap of a blocking union
import sys, numpy as np
from ortools.sat.python import cp_model
from kmodel import build, hist

def solve(q, mode, tl=300):
    M=build(q); h=hist(M); n1=M['n1']
    m=cp_model.CpModel(); x=[m.NewBoolVar(f"x{P}") for P in range(n1)]
    loads=[]
    for g in range(n1):
        L=sum(int(h[(P+g)%n1])*x[P] for P in range(n1) if h[(P+g)%n1])
        m.Add(L>=1); loads.append(L)
    if mode=='t':
        m.Minimize(sum(x))
    else:
        C=m.NewIntVar(1,4*n1,"C")
        for L in loads: m.Add(L<=C)
        m.Minimize(C)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=2
    r=s.Solve(m)
    J=[P for P in range(n1) if s.Value(x[P])]
    cap=max(sum(int(h[(P+g)%n1]) for P in J) for g in range(n1))
    return s.StatusName(r), len(J), cap, s.BestObjectiveBound()

if __name__=="__main__":
    mode=sys.argv[1]; tl=float(sys.argv[2])
    for q in map(int,sys.argv[3:]):
        print(q, mode, solve(q,mode,tl), flush=True)
