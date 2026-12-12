import sys
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave8_flag_redei/W8-flag')
from flag import Flag, tvec, profiles
from ortools.sat.python import cp_model
q,s=11,19; t=tvec(q,s,4); print(t)
x={(4,3,0,5):6,(5,1,1,5):12,(6,0,0,6):1}
Pout=profiles(q,s-q-1,t); print(Pout)
m=cp_model.CpModel(); Z={b:m.NewIntVar(0,114,str(b)) for b in Pout}
m.Add(sum(Z.values())==q*q+q+1-s)
for i in range(1,5):
    for j in range(i,5):
        lhs=sum(a[i-1]*a[j-1]*c for a,c in x.items())
        m.Add(sum(b[i-1]*b[j-1]*Z[b] for b in Pout)+lhs==t[i]*t[j]+(q*t[i] if i==j else 0))
    lhs=sum(a[i-1]*c for a,c in x.items())
    m.Add(sum(b[i-1]*Z[b] for b in Pout)+lhs==(q+1)*t[i])
class CB(cp_model.CpSolverSolutionCallback):
    def __init__(s):super().__init__(); s.n=0
    def on_solution_callback(s):
        s.n+=1; print({b:s.Value(v) for b,v in Z.items() if s.Value(v)})
sv=cp_model.CpSolver(); sv.parameters.enumerate_all_solutions=True
cb=CB(); sv.Solve(m,cb); print(cb.n)
