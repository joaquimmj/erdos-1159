# For small prime p: which sizes s admit a blocking set with all line loads in 1..4 ? (CP-SAT, exact)
import sys, itertools, json
from ortools.sat.python import cp_model
def plane(p):
    pts=[]
    for a in range(p):
        for b in range(p): pts.append((a,b,1))
    for a in range(p): pts.append((a,1,0))
    pts.append((1,0,0))
    idx={P:i for i,P in enumerate(pts)}
    lines=[]
    for L in pts:
        lines.append([i for i,P in enumerate(pts) if (L[0]*P[0]+L[1]*P[1]+L[2]*P[2])%p==0])
    return pts,lines
def solve(p,s,tl=120):
    pts,lines=plane(p)
    m=cp_model.CpModel()
    x=[m.NewBoolVar(f"x{i}") for i in range(len(pts))]
    for L in lines:
        m.AddLinearConstraint(sum(x[i] for i in L),1,4)
    m.Add(sum(x)==s)
    sv=cp_model.CpSolver(); sv.parameters.max_time_in_seconds=tl; sv.parameters.num_workers=8
    r=sv.Solve(m)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        S=[i for i in range(len(pts)) if sv.Value(x[i])]
        t=[0]*5
        for L in lines: t[sum(1 for i in L if i in set(S))]+=1
        return 'SAT',[pts[i] for i in S],t
    return ('UNSAT' if r==cp_model.INFEASIBLE else 'UNKNOWN'),None,None
if __name__=="__main__":
    p=int(sys.argv[1]); lo=int(sys.argv[2]); hi=int(sys.argv[3]); tl=float(sys.argv[4]) if len(sys.argv)>4 else 120
    out={}
    for s in range(lo,hi+1):
        st,S,t=solve(p,s,tl)
        c=(s-p-1)%3
        D=(24*p+9-(2*s-4*p-5)**2)/8
        print(f"p={p} s={s} class={c} D={D} {st} t={t}",flush=True)
        if S: out[s]=S
    json.dump(out,open(f"sets_p{p}.json","w"))  # local output, not committed
