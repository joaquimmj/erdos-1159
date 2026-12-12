# flag + per-line histograms + off/off pair identities with z free (CP-SAT products)
import sys,time,itertools
from collections import defaultdict
from hist import *
from flag import tvec
def solve_case(q,s,t3,tl=300,pairs=True,x=None,workers=2):
    F,H=build(q,s,t3,x,None,star=False,pairs=False)
    m=cp_model.CpModel(); V={}
    for k,name in enumerate(F.vars):
        ub=F.ub[k]; V[name]=m.NewIntVar(0,int(ub) if ub is not None else 10**6,str(k))
    for row,rhs,tag in F.eqs:
        m.Add(sum(c*V[v] for v,c in row.items())==rhs)
    if pairs:
        Pz=F.Pout; N=F.N-s
        for b1,b2 in itertools.combinations_with_replacement(Pz,2):
            row=defaultdict(int)
            for key,hv in H.items():
                for cnt,v in hv:
                    c=cnt[b1]*(cnt[b2]-d(b1,b2))
                    if c: row[v]+=c
            P=m.NewIntVar(0,N*N,'');
            if b1==b2:
                zm=m.NewIntVar(-1,N,''); m.Add(zm==V[F.Z[b1]]-1); m.AddMultiplicationEquality(P,[V[F.Z[b1]],zm])
            else:
                m.AddMultiplicationEquality(P,[V[F.Z[b1]],V[F.Z[b2]]])
            m.Add(sum(c*V[v] for v,c in row.items())==P)
    sv=cp_model.CpSolver(); sv.parameters.num_workers=workers; sv.parameters.max_time_in_seconds=tl
    r=sv.Solve(m); st=sv.StatusName(r)
    sol={n:sv.Value(V[n]) for n in F.vars if sv.Value(V[n])} if r in (cp_model.OPTIMAL,cp_model.FEASIBLE) else None
    return st,sol,sv.WallTime()
if __name__=='__main__':
    q=int(sys.argv[1]); pairs=sys.argv[2]=='1'; tl=float(sys.argv[4])
    for s in map(int,sys.argv[3].split(',')):
        for t3 in range(0,300):
            if tvec(q,s,t3) is None: continue
            st,sol,tm=solve_case(q,s,t3,tl=tl,pairs=pairs,workers=1)
            xs={k[1]:v for k,v in (sol or {}).items() if k[0]=='x'}
            zs={k[1]:v for k,v in (sol or {}).items() if k[0]=='z'}
            print('q',q,'s',s,'t3',t3,'pairs',pairs,st,round(tm,1),xs,zs,flush=True)
            if sol: json.dump({str(k):v for k,v in sol.items()},open(f'sol_q{q}_s{s}_t{t3}_p{int(pairs)}.json','w'))
