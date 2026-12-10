"""Enumerate all x (S-profile count vectors) for which flag+Q is feasible, by CP-SAT with blocking clauses on x."""
import sys, json
from collections import defaultdict
from ortools.sat.python import cp_model
from flag import Flag, tvec
def enum_x(F, tl=100, maxn=200):
    xs=[]
    while len(xs)<maxn:
        m=cp_model.CpModel(); big=F.N*(F.q+1); V={}
        for k,v in enumerate(F.vars):
            V[v]=m.NewIntVar(0,int(F.ub[k] if F.ub[k] is not None else big),str(k))
        for row,rhs,tag in F.eqs: m.Add(sum(c*V[v] for v,c in row.items())==rhs)
        prods={}
        def prod(a,b):
            if (a,b) not in prods:
                p=m.NewIntVar(0,F.s*F.N,'p%d'%len(prods)); m.AddMultiplicationEquality(p,[V[a],V[b]]); prods[a,b]=p
            return prods[a,b]
        for ia,a in enumerate(F.Pin):
            for a2 in F.Pin[ia:]:
                row=[]
                for (i,M),wv in F.W.items():
                    if i<2: continue
                    c=M.count(a)*(M.count(a2)-(1 if a==a2 else 0))
                    if c: row.append(c*V[wv])
                p=prod(F.X[a],F.X[a2])
                m.Add(sum(row)==(p-V[F.X[a]] if a==a2 else p))
        for b in F.Pout:
            for a in F.Pin:
                row=[M.count(a)*V[uv] for i in (1,2,3,4) for M,uv in F.Uib[i,b] if M.count(a)]
                m.Add(sum(row)==prod(F.Z[b],F.X[a]))
        for x in xs:  # block
            bs=[]
            for a in F.Pin:
                bb=m.NewBoolVar('')
                m.Add(V[F.X[a]]!=x[a]).OnlyEnforceIf(bb)
                bs.append(bb)
            m.AddBoolOr(bs)
        sol=cp_model.CpSolver(); sol.parameters.max_time_in_seconds=tl; sol.parameters.num_workers=2
        st=sol.StatusName(sol.Solve(m))
        if st not in ('OPTIMAL','FEASIBLE'):
            return xs, st
        x={a:sol.Value(V[F.X[a]]) for a in F.Pin}
        xs.append(x); print('  x',{a:v for a,v in x.items() if v},flush=True)
    return xs,'MAXN'
if __name__=='__main__':
    q,s,t3=map(int,sys.argv[1:4])
    F=Flag(q,s,tvec(q,s,t3)); print('Pin',F.Pin)
    xs,st=enum_x(F)
    print('done',len(xs),st)
    json.dump([[list(a),v] for x in xs for a,v in x.items()],open(f'xs_q{q}_s{s}_t{t3}.json','w'))
    json.dump([{str(a):v for a,v in x.items()} for x in xs],open(f'xs_q{q}_s{s}_t{t3}.json','w'))
