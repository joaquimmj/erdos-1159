import sys, itertools, time
from ortools.sat.python import cp_model
sys.path.insert(0,'/home/user/erdos-1159/src')
from gen_cube import plane, norm

def solve(p, Emax=4, minneg=1, C=4, tlim=60, workers=2, extra=None, fix_hole=True, allow_two=True, maxneg=None):
    pts, idx, lines = plane(p)
    N=len(pts)
    m=cp_model.CpModel()
    a=[m.NewBoolVar(f"a{i}") for i in range(N)]  # -1
    b=[m.NewBoolVar(f"b{i}") for i in range(N)]  # +1
    c=[m.NewBoolVar(f"c{i}") for i in range(N)]  # +2
    if not allow_two:
        for v in c: m.Add(v==0)
    for i in range(N): m.Add(a[i]+b[i]+c[i]<=1)
    for L in lines:
        s=sum(b[i]+2*c[i]-a[i] for i in L)
        m.Add(s>=1); m.Add(s<=C)
    m.Add(2*sum(a)+2*sum(c)<=Emax)
    m.Add(sum(a)>=minneg)
    if maxneg is not None: m.Add(sum(a)<=maxneg)
    if fix_hole:
        m.Add(a[idx[(0,0,1)]]==1)
    if extra: extra(m,a,b,c,pts,idx,lines)
    sv=cp_model.CpSolver(); sv.parameters.max_time_in_seconds=tlim; sv.parameters.num_workers=workers
    t=time.time(); st=sv.Solve(m)
    res=sv.StatusName(st)
    sol=None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol={i:(-1 if sv.Value(a[i]) else (2 if sv.Value(c[i]) else 1)) for i in range(N) if sv.Value(a[i]) or sv.Value(b[i]) or sv.Value(c[i])}
    return res, time.time()-t, sol, pts, lines

def check(sol, lines, C=4):
    for L in lines:
        s=sum(sol.get(i,0) for i in L)
        if not (1<=s<=C): return False
    return True

if __name__=="__main__":
    p=int(sys.argv[1]); Emax=int(sys.argv[2]); tl=float(sys.argv[3])
    res,t,sol,pts,lines=solve(p,Emax=Emax,tlim=tl)
    print(p,Emax,res,round(t,1))
    if sol:
        print("check",check(sol,lines), "M",sum(sol.values()), "defects",{pts[i]:v for i,v in sol.items() if v!=1}, "size", len(sol))
