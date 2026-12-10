# S-internal (linear-space / triangle) layer for family (a), r given: typed linear space existence
import itertools, sys, json
from ortools.sat.python import cp_model
r=int(sys.argv[1]); tl=float(sys.argv[2])
assert r%2==0
nA,nB=4*r+1,2*r+4; typ=['A']*nA+['B']*nB; n=nA+nB
c=0; W={'AA':7*r+c,'AB':2*r+4-2*c,'BBBB':r//2+1,'AABB':2*r*r+4*r,'AAAA':(2*r*r-3*r)//2}
deg={'A':{2:4,4:2*r},'B':{2:1,4:2*r+1}}
m=cp_model.CpModel(); B={}
key=lambda T:''.join(sorted(typ[p] for p in T))
for k in (2,4):
    for T in itertools.combinations(range(n),k):
        if key(T) in W: B[T]=m.NewBoolVar('')
inc={pr:[] for pr in itertools.combinations(range(n),2)}
for T,v in B.items():
    for pr in itertools.combinations(T,2): inc[pr].append(v)
for pr,l in inc.items(): m.AddExactlyOne(l)
for p in range(n):
    for k in (2,4): m.Add(sum(v for T,v in B.items() if len(T)==k and p in T)==deg[typ[p]][k])
for kk,cc in W.items(): m.Add(sum(v for T,v in B.items() if key(T)==kk)==cc)
sv=cp_model.CpSolver(); sv.parameters.num_workers=1; sv.parameters.max_time_in_seconds=tl
st=sv.Solve(m); print('r',r,sv.StatusName(st),sv.WallTime())
if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    sol=[T for T,v in B.items() if sv.Value(v)]; json.dump(sol,open(f'lsfam_r{r}.json','w')); print(len(sol))
