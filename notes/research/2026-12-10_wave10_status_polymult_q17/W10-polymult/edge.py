# For each q,C,s: integer profiles (t_1..t_C) satisfying standard eqs; apply all two-valued multiplicity cuts
# (exact integer search over b,c,k). Report sizes s where every integer profile is killed, and compare with
# simple known bounds: Blokhuis s>=3(q+1)/2 (q prime), Ball arc bound s<=(C-1)q+1 (q prime, C<=(q+3)/2).
import math, sys, itertools
from cmp import polybound
from ortools.sat.python import cp_model
def killed_all(q,s,C,cuts):
    N=q*q+q+1
    m=cp_model.CpModel()
    t={j:m.NewIntVar(0,N,f"t{j}") for j in range(1,C+1)}
    m.Add(sum(t.values())==N)
    m.Add(sum(j*t[j] for j in t)==s*(q+1))
    m.Add(sum(j*(j-1)*t[j] for j in t)==s*(s-1))
    for (k,up,B) in cuts:
        m.Add(sum(t[j] for j in t if ((j>=k) if up else (j<=k)))<=B)
    sol=cp_model.CpSolver(); sol.parameters.num_workers=1; sol.parameters.max_time_in_seconds=20
    st=sol.Solve(m)
    return {cp_model.OPTIMAL:"Optimal",cp_model.FEASIBLE:"Optimal",cp_model.INFEASIBLE:"Infeasible"}.get(st,"Unknown")
def feasible_nocut(q,s,C): return killed_all(q,s,C,[])
C=int(sys.argv[1])
for q in [int(a) for a in sys.argv[2:]]:
    out=[]
    for s in range(q+2,(C-1)*(q+1)+2):
        if feasible_nocut(q,s,C)!="Optimal": continue
        cuts=[]
        for k in range(1,C+1):
            for up in (True,False):
                P,arg=polybound(q,s,k,up,q+3,2*q+4)
                if P is not None: cuts.append((k,up,P))
        st=killed_all(q,s,C,cuts)
        if st!="Optimal": out.append(s)
    feas=[s for s in range(q+2,(C-1)*(q+1)+2) if feasible_nocut(q,s,C)=="Optimal"]
    print(f"C={C} q={q} int-feasible s in [{min(feas)},{max(feas)}] (#{len(feas)}); killed by poly cuts: {out}; Blokhuis lb={math.ceil(3*(q+1)/2)} Ball ub={(C-1)*q+1}",flush=True)
