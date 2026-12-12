import sys, json
sys.path.insert(0,'.')
from gf import PG, normalize
from ortools.sat.python import cp_model
from gen import minimalize
G=PG(27); F=G.F
def frob(x): return F.mul[F.mul[x][x]][x]
perm=[G.idx[normalize(F,tuple(frob(c) for c in v))] for v in G.P]
cls=[-1]*G.N; k=0
for i in range(G.N):
    if cls[i]<0:
        j=i
        while cls[j]<0: cls[j]=k; j=perm[j]
        k+=1
print('orbits',k)
m=cp_model.CpModel(); y=[m.NewBoolVar('y%d'%i) for i in range(k)]
for l in G.L:
    e=sum(y[cls[P]] for P in l); m.Add(e>=1); m.Add(e<=4)
s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=float(sys.argv[1]); s.parameters.num_workers=2
r=s.Solve(m); print(s.StatusName(r))
if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    S=[P for P in range(G.N) if s.Value(y[cls[P]])]; M=minimalize(G,S,0); ld=G.loads(M)
    print(len(S),len(M),min(ld),max(ld)); json.dump([M],open('sets_q27.json','w'))
