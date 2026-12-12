import sys,random,time,json
from ortools.sat.python import cp_model
from gf import pg
def feasible(L,R,C,tl=60):
    Rs=set(R); m=cp_model.CpModel(); x={i:m.NewBoolVar(f"x{i}") for i in R}
    for l in L:
        v=[x[i] for i in l if i in Rs]
        if not v: continue
        m.Add(sum(v)>=1)
        if len(v)>C: m.Add(sum(v)<=C)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=1
    r=s.Solve(m)
    if r==cp_model.OPTIMAL or r==cp_model.FEASIBLE: return True
    if r==cp_model.INFEASIBLE: return False
    return None
def capR(L,R,start=2,tl=150):
    C=start
    while True:
        f=feasible(L,R,C,tl)
        if f: return C,True
        if f is None: return C,None
        C+=1
if __name__=="__main__":
    q=int(sys.argv[1]); S=int(sys.argv[2]); rho=float(sys.argv[3]) if len(sys.argv)>3 else 0.5
    pts,L=pg(q); n=len(pts)
    out=[]
    for s in range(S):
        rng=random.Random(1000*q+s)
        R=[i for i in range(n) if rng.random()<rho]
        t=time.time(); C,ok=capR(L,R,3)
        out.append(C)
        print(json.dumps(dict(q=q,s=s,R=len(R),cap=C,proved=ok,t=round(time.time()-t,1))),flush=True)
    from collections import Counter; print("SUMMARY",q,rho,sorted(Counter(out).items()))
