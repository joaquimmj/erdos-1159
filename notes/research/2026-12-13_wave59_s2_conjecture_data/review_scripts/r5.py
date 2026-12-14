import sys; sys.path.insert(0,'.')
from ind import *
p,C=11,3
P=pts(p); L=lines_through(P,p)
m=cp_model.CpModel(); x=[m.NewBoolVar('') for _ in P]
for l in L:
    y=m.NewBoolVar(''); s=sum(x[i] for i in l); m.Add(s>=3*y); m.Add(s<=1+(C-1)*y)
for v in [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1)]: m.Add(x[P.index(nrm(v,p))]==1)
m.Add(sum(x)>=19)
sv=cp_model.CpSolver(); sv.parameters.num_workers=1; sv.parameters.max_time_in_seconds=300
st=sv.Solve(m); T=[P[i] for i in range(len(P)) if sv.Value(x[i])]
print(sv.StatusName(st), round(sv.WallTime(),1), len(T), spec(T,p), T)
