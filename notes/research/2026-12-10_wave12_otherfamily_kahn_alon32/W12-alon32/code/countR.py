# For random R, enumerate minimal blocking sets of PG(2,q) inside R with cap<=C (minimality enforced via tangent constraints)
import sys,random,time,json
from ortools.sat.python import cp_model
from gf import pg
class CB(cp_model.CpSolverSolutionCallback):
    def __init__(s,x,lim): super().__init__(); s.x=x; s.n=0; s.sizes={}; s.lim=lim
    def on_solution_callback(s):
        k=sum(s.Value(v) for v in s.x.values()); s.n+=1; s.sizes[k]=s.sizes.get(k,0)+1
        if s.n>=s.lim: s.StopSearch()
def count(L,R,C,lim=10**6,tl=600):
    Rs=set(R); m=cp_model.CpModel(); x={i:m.NewBoolVar(f"x{i}") for i in R}
    inc={i:[] for i in R}
    tang={}
    for j,l in enumerate(L):
        v=[i for i in l if i in Rs]
        if not v: return 0,{},'MISSED'
        m.Add(sum(x[i] for i in v)>=1)
        if len(v)>C: m.Add(sum(x[i] for i in v)<=C)
        # t[j,i]: line j is tangent at i : x_i and all others 0
        for i in v:
            t=m.NewBoolVar("")
            m.AddImplication(t,x[i])
            for k in v:
                if k!=i: m.AddImplication(t,x[k].Not())
            m.AddBoolOr([t,x[i].Not()]+[x[k] for k in v if k!=i])
            inc[i].append(t)
    for i in R: m.AddBoolOr(inc[i]+[x[i].Not()])  # minimal: each chosen point has a tangent
    s=cp_model.CpSolver(); s.parameters.enumerate_all_solutions=True; s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=1
    cb=CB(x,lim); r=s.Solve(m,cb)
    return cb.n,cb.sizes,s.StatusName(r)
if __name__=="__main__":
    q=int(sys.argv[1]); S=int(sys.argv[2]); C=int(sys.argv[3]); rho=float(sys.argv[4]) if len(sys.argv)>4 else 0.5
    pts,L=pg(q); n=len(pts)
    for s in range(S):
        rng=random.Random(7777*q+s)
        R=[i for i in range(n) if rng.random()<rho]
        t=time.time(); r=count(L,R,C)
        if False: print(json.dumps(dict(q=q,s=s,R=len(R),note="line missed"))); continue
        N,sz,st=r
        print(json.dumps(dict(q=q,s=s,R=len(R),C=C,count=N,sizes=sorted(sz.items()),status=st,t=round(time.time()-t,1))),flush=True)
