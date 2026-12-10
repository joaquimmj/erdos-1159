# independent CP-SAT: terminal signed weightings, no symmetry breaking beyond fixing hole at (0,0,1)
import sys,time; sys.path.insert(0,'/home/user/erdos-1159/src')
from gen_cube import plane
from ortools.sat.python import cp_model
def run(p,nh,n2,tl=600):
    pts,idx,lines=plane(p);N=len(pts)
    md=cp_model.CpModel()
    v=[md.NewIntVar(-1,2,'') for i in range(N)]
    h=[md.NewBoolVar('') for i in range(N)]; t=[md.NewBoolVar('') for i in range(N)]; o=[md.NewBoolVar('') for i in range(N)]
    for i in range(N):
        md.Add(v[i]==-1).OnlyEnforceIf(h[i]); md.Add(v[i]!=-1).OnlyEnforceIf(h[i].Not())
        md.Add(v[i]==2).OnlyEnforceIf(t[i]); md.Add(v[i]!=2).OnlyEnforceIf(t[i].Not())
        md.Add(v[i]==1).OnlyEnforceIf(o[i]); md.Add(v[i]!=1).OnlyEnforceIf(o[i].Not())
    md.Add(sum(h)==nh); md.Add(sum(t)==n2); md.Add(v[idx[(0,0,1)]]==-1)
    S=[];is1=[];is4=[]
    for l in lines:
        s=sum(v[i] for i in l); md.Add(s>=1); md.Add(s<=4)
        a=md.NewBoolVar('');b=md.NewBoolVar('')
        md.Add(s==1).OnlyEnforceIf(a); md.Add(s>=2).OnlyEnforceIf(a.Not())
        md.Add(s==4).OnlyEnforceIf(b); md.Add(s<=3).OnlyEnforceIf(b.Not())
        is1.append(a);is4.append(b)
    onL=[[j for j,l in enumerate(lines) if i in l] for i in range(N)]
    for i in range(N):
        md.AddBoolOr([is1[j] for j in onL[i]]).OnlyEnforceIf(o[i])
        md.AddBoolOr([is1[j] for j in onL[i]]).OnlyEnforceIf(t[i])
        md.AddBoolOr([is4[j] for j in onL[i]]).OnlyEnforceIf(h[i])
    sv=cp_model.CpSolver(); sv.parameters.max_time_in_seconds=tl; sv.parameters.num_workers=1
    t0=time.time(); st=sv.Solve(md)
    print(p,'holes',nh,'twos',n2,sv.StatusName(st),round(time.time()-t0,1),flush=True)
for p,nh,n2 in [(5,1,0),(5,2,0),(5,1,1),(5,0,1),(5,0,2),(7,1,1),(7,1,0),(7,2,0)]:
    run(p,nh,n2)
