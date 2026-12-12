# Linear-space layer with the witness's exact line compositions.
import itertools, sys, json
from ortools.sat.python import cp_model
prof = [(6,0,0,6)] + [(4,3,0,5)]*6 + [(5,1,1,5)]*12
typ = ['C']+['A']*6+['B']*12
n=len(prof)
W={'AA':9,'BB':6,'BBB':4,'AABB':6,'ABBB':12,'ABBC':6}
m=cp_model.CpModel(); B={}
for k in (2,3,4):
    for T in itertools.combinations(range(n),k):
        key=''.join(sorted(typ[p] for p in T))
        if key in W: B[T]=m.NewBoolVar(str(T))
for pr in itertools.combinations(range(n),2):
    m.AddExactlyOne([v for T,v in B.items() if pr[0] in T and pr[1] in T])
for p in range(n):
    for k in (2,3,4):
        m.Add(sum(v for T,v in B.items() if len(T)==k and p in T)==prof[p][k-1])
for key,c in W.items():
    m.Add(sum(v for T,v in B.items() if ''.join(sorted(typ[p] for p in T))==key)==c)
# symmetry: C lines fixed
for i in range(6):
    m.Add(B[(0,1+i,7+2*i,8+2*i)]==1)
s=cp_model.CpSolver(); s.parameters.num_workers=2; s.parameters.max_time_in_seconds=900
r=s.Solve(m); print(s.StatusName(r), s.WallTime())
if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    sol=[T for T,v in B.items() if s.Value(v)]; print(sol); json.dump(sol,open('ls_witness.json','w'))
