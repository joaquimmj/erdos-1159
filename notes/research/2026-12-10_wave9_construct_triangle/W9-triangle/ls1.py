# Linear-space layer: does a linear space on S (19 pts) exist with given point profiles?
import itertools, sys
from ortools.sat.python import cp_model
prof = [(6,0,0,6)]*1 + [(4,3,0,5)]*6 + [(5,1,1,5)]*12
n=len(prof)
m=cp_model.CpModel()
B={}
for k in (2,3,4):
    for T in itertools.combinations(range(n),k):
        if all(prof[p][k-1]>0 for p in T):
            B[T]=m.NewBoolVar(str(T))
for pr in itertools.combinations(range(n),2):
    m.Add(sum(v for T,v in B.items() if pr[0] in T and pr[1] in T)==1)
for p in range(n):
    for k in (2,3,4):
        m.Add(sum(v for T,v in B.items() if len(T)==k and p in T)==prof[p][k-1])
s=cp_model.CpSolver(); s.parameters.num_workers=2; s.parameters.max_time_in_seconds=600
r=s.Solve(m); print(s.StatusName(r), s.WallTime())
if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    print([T for T,v in B.items() if s.Value(v)])
