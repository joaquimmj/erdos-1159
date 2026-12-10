# reduced signed cap-C configurations with a hole at x=(0,0,1), symmetry-broken.
import sys, time
from ortools.sat.python import cp_model
sys.path.insert(0,'/home/user/erdos-1159/src')
from gen_cube import plane

def build(p, Emax, C=4, reduced=True, symbreak=True, nholes=None):
    pts, idx, lines = plane(p); N=len(pts)
    m=cp_model.CpModel()
    a=[m.NewBoolVar("") for i in range(N)]; b=[m.NewBoolVar("") for i in range(N)]; c=[m.NewBoolVar("") for i in range(N)]
    for i in range(N): m.Add(a[i]+b[i]+c[i]<=1)
    S=[]; onL=[[] for _ in range(N)]
    for j,L in enumerate(lines):
        s=m.NewIntVar(1,C,""); m.Add(s==sum(b[i]+2*c[i]-a[i] for i in L)); S.append(s)
        for i in L: onL[i].append(j)
    m.Add(2*sum(a)+2*sum(c)<=Emax)
    if nholes is not None: m.Add(sum(a)==nholes)
    x=idx[(0,0,1)]; m.Add(a[x]==1)
    if reduced:
        is1=[];isC=[]
        for j in range(len(lines)):
            u=m.NewBoolVar(""); m.Add(S[j]==1).OnlyEnforceIf(u); m.Add(S[j]>=2).OnlyEnforceIf(u.Not()); is1.append(u)
            v=m.NewBoolVar(""); m.Add(S[j]==C).OnlyEnforceIf(v); m.Add(S[j]<=C-1).OnlyEnforceIf(v.Not()); isC.append(v)
        for i in range(N):
            m.AddBoolOr([is1[j] for j in onL[i]]).OnlyEnforceIf(b[i])   # 1-point on tangent
            m.AddBoolOr([is1[j] for j in onL[i]]).OnlyEnforceIf(c[i])   # 2-point on a sum-1 line (else reduce 2->1)
            m.AddBoolOr([isC[j] for j in onL[i]]).OnlyEnforceIf(a[i])   # hole on a sum-C line (else fill)
    if symbreak:
        # lines through x: Y=0 -> pts (1,0,z); X=0 -> (0,1,z); X=Y -> (1,1,z)
        def line_through(P,Q):
            return [j for j,L in enumerate(lines) if idx[P] in L and idx[Q] in L][0]
        lA=line_through((0,0,1),(1,0,0)); lB=line_through((0,0,1),(0,1,0)); lC=line_through((0,0,1),(1,1,0))
        thru=[j for j in onL[x]]
        # defect-free (other than x) indicator per line through x
        t={}
        dfree={}
        for j in thru:
            t[j]=sum(b[i] for i in lines[j] if i!=x)
            d=m.NewBoolVar(""); 
            others=[a[i] for i in lines[j] if i!=x]+[c[i] for i in lines[j] if i!=x]
            m.AddBoolOr(others).OnlyEnforceIf(d.Not())
            for o in others: m.AddImplication(o, d.Not())
            dfree[j]=d
        for j in (lA,lB,lC): m.Add(dfree[j]==1)
        m.Add(t[lA]>=t[lB]); m.Add(t[lB]>=t[lC])
        for j in thru:
            if j in (lA,lB,lC): continue
            m.Add(t[j]<=t[lC]).OnlyEnforceIf(dfree[j])
        m.Add(b[idx[(1,0,0)]]==1); m.Add(b[idx[(1,0,1)]]==1); m.Add(b[idx[(0,1,0)]]==1)
    return m,a,b,c,pts,lines

def run(p,Emax,tl,workers=2,**kw):
    m,a,b,c,pts,lines=build(p,Emax,**kw)
    sv=cp_model.CpSolver(); sv.parameters.max_time_in_seconds=tl; sv.parameters.num_workers=workers
    t=time.time(); st=sv.Solve(m); 
    out=[p,Emax,kw,sv.StatusName(st),round(time.time()-t,1)]
    sol=None
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        sol={i:(-1 if sv.Value(a[i]) else 2 if sv.Value(c[i]) else 1) for i in range(len(pts)) if sv.Value(a[i])+sv.Value(b[i])+sv.Value(c[i])}
        ok=all(1<=sum(sol.get(i,0) for i in L)<=4 for L in lines)
        out+=["check",ok,"M",sum(sol.values()),"|T|",sum(1 for v in sol.values() if v>0),"defects",{pts[i]:v for i,v in sol.items() if v!=1}]
    print(*out,flush=True); return sol
if __name__=="__main__":
    p=int(sys.argv[1]);E=int(sys.argv[2]);tl=float(sys.argv[3])
    run(p,E,tl)
