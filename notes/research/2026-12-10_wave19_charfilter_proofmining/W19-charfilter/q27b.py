import sys, json, random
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
size=[cls.count(c) for c in range(k)]
out=set(map(tuple,json.load(open('sets_q27.json'))))
for seed,smax in [(1,52),(2,60),(3,66)]:
    m=cp_model.CpModel(); y=[m.NewBoolVar('y%d'%i) for i in range(k)]
    for l in G.L:
        e=sum(y[cls[P]] for P in l); m.Add(e>=1); m.Add(e<=4)
    m.Add(sum(size[c]*y[c] for c in range(k))<=smax)
    rnd=random.Random(seed); m.Minimize(sum(rnd.randint(0,3)*y[c] for c in range(k)))
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=float(sys.argv[1]); s.parameters.num_workers=2; s.parameters.random_seed=seed
    r=s.Solve(m); print(seed,smax,s.StatusName(r),flush=True)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        S=[P for P in range(G.N) if s.Value(y[cls[P]])]
        for t in range(2):
            M=minimalize(G,S,t); out.add(tuple(M))
        print(len(S),sorted(len(x) for x in out),flush=True)
        json.dump(sorted(out),open('sets_q27.json','w'))
