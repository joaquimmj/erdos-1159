import sys,time; sys.path.insert(0,'/home/user/erdos-1159/src')
from gen_cube import plane
from ortools.sat.python import cp_model
for p in (4,5,7):
  if p==4: continue
  pts,idx,lines=plane(p);N=len(pts)
  md=cp_model.CpModel()
  v=[md.NewIntVar(-2,3,'') for i in range(N)]
  e=[md.NewIntVar(0,6,'') for i in range(N)]
  for i in range(N):
    md.AddElement(v[i]+2,[6,2,0,0,2,6],e[i])
  md.Add(sum(e)==6)
  for l in lines:
    s=sum(v[i] for i in l); md.Add(s>=1); md.Add(s<=4)
  sv=cp_model.CpSolver(); sv.parameters.max_time_in_seconds=300; sv.parameters.num_workers=1
  print(p,'E=6',sv.StatusName(sv.Solve(md)),flush=True)
# control: q=3 (3|q) should allow E=6?
pts,idx,lines=plane(3);N=len(pts)
md=cp_model.CpModel()
v=[md.NewIntVar(-2,3,'') for i in range(N)];e=[md.NewIntVar(0,6,'') for i in range(N)]
for i in range(N): md.AddElement(v[i]+2,[6,2,0,0,2,6],e[i])
md.Add(sum(e)==6)
for l in lines:
  s=sum(v[i] for i in l); md.Add(s>=1); md.Add(s<=4)
sv=cp_model.CpSolver(); print(3,'E=6',sv.StatusName(sv.Solve(md)))
