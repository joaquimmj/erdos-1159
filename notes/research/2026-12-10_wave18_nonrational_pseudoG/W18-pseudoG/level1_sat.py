# Search Level-1 pseudo-G: integer weights w on AG(2,p) (values -1..3), ideal line = delta_{P0}, P0=(0:1:0),
# all line sums in [1,4] (vertical lines get +1 from P0), excess E=sum w(w-1) >= 2.
import sys, json
from ortools.sat.python import cp_model
p=int(sys.argv[1]); tl=float(sys.argv[2]); HI=int(sys.argv[3]) if len(sys.argv)>3 else 2
m=cp_model.CpModel()
w={}; ex={}
for a in range(p):
    for b in range(p):
        w[a,b]=m.NewIntVar(-1,HI,f'w{a}_{b}')
        # excess: w(w-1) in {2 for -1, 0,0, 2 for 2}
        bm=m.NewBoolVar(''); b2=m.NewBoolVar('')
        m.Add(w[a,b]==-1).OnlyEnforceIf(bm); m.Add(w[a,b]!=-1).OnlyEnforceIf(bm.Not())
        m.Add(w[a,b]==2).OnlyEnforceIf(b2); m.Add(w[a,b]!=2).OnlyEnforceIf(b2.Not())
        ex[a,b]=(bm,b2)
E=sum(2*x+2*y for x,y in ex.values())
m.Add(E>=2); m.Add(E<=6)
for mm in range(p):
    for c in range(p):
        L=sum(w[x,(mm*x+c)%p] for x in range(p))
        m.Add(L>=1); m.Add(L<=4)
for a in range(p):
    L=sum(w[a,b] for b in range(p))+1
    m.Add(L>=1); m.Add(L<=4)
# symmetry: none (keep it simple/independent)
s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=2
st=s.Solve(m)
print('p',p,'status',s.StatusName(st),'time',s.WallTime())
if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    sol={f'{a},{b}':s.Value(w[a,b]) for a in range(p) for b in range(p)}
    json.dump(sol,open(f'level1_p{p}_hi{HI}.json','w'))
    print({k:v for k,v in sol.items() if v not in (0,)})
