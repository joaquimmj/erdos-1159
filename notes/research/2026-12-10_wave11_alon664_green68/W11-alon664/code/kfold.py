# k-fold simultaneous capped blocking: k independent uniformly random relabelings of PG(2,p).
# min C such that exists S meeting every line of every copy in 1..C points. CP-SAT, time-limited.
import sys, random, time, json
import numpy as np
sys.path.insert(0,'/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/scripts')
from pg import incidence
from ortools.sat.python import cp_model

def feasible(lines_all, n, C, tl, seed=0):
    m=cp_model.CpModel()
    x=[m.NewBoolVar(f"x{i}") for i in range(n)]
    for L in lines_all:
        s=sum(x[i] for i in L)
        m.Add(s>=1); m.Add(s<=C)
    sol=cp_model.CpSolver()
    sol.parameters.max_time_in_seconds=tl
    sol.parameters.num_workers=2
    sol.parameters.random_seed=seed
    r=sol.Solve(m)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        S=[i for i in range(n) if sol.Value(x[i])]
        return 'SAT',S
    if r==cp_model.INFEASIBLE: return 'UNSAT',None
    return 'UNKNOWN',None

def run(p,k,seed,tl):
    L=incidence(p); n=len(L)
    rng=random.Random(seed)
    lines_all=[]
    for i in range(k):
        perm=list(range(n))
        if i>0: rng.shuffle(perm)
        for l in L: lines_all.append(sorted(perm[j] for j in l))
    res={}
    C=2
    while True:
        st,S=feasible(lines_all,n,C,tl,seed)
        res[C]=st
        if st=='SAT':
            # verify
            Sset=set(S); 
            loads=[len(Sset.intersection(l)) for l in lines_all]
            assert min(loads)>=1 and max(loads)<=C
            return C,res,len(S)
        C+=1
        if C>20: return None,res,None

if __name__=="__main__":
    p=int(sys.argv[1]); ks=[int(a) for a in sys.argv[2].split(',')]; seeds=int(sys.argv[3]); tl=float(sys.argv[4])
    for k in ks:
        for sd in range(seeds):
            t=time.time()
            C,res,sz=run(p,k,sd,tl)
            print(json.dumps({"p":p,"k":k,"seed":sd,"minC_upper":C,"status":res,"size":sz,"sec":round(time.time()-t,1)}),flush=True)
