import sys, json
sys.path.insert(0,'.')
from singer import *
q=int(sys.argv[1]); d=int(sys.argv[2]); tl=float(sys.argv[3]); smax=int(sys.argv[4])
G=PG(q); orb=singer(G); N=G.N; pos={p:i for i,p in enumerate(orb)}; m=N//d; cls=[pos[P]%m for P in range(N)]
mod=cp_model.CpModel(); y=[mod.NewBoolVar('y%d'%i) for i in range(m)]
for l in G.L:
    e=sum(y[cls[P]] for P in l); mod.Add(e>=1); mod.Add(e<=4)
mod.Add(d*sum(y)<=smax); mod.Minimize(sum(y))
s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=2
r=s.Solve(mod); print(q,d,s.StatusName(r))
if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    S=[P for P in range(N) if s.Value(y[cls[P]])]; out=set()
    for k in range(5):
        M=minimalize(G,S,k); ld=G.loads(M); assert min(ld)>=1 and max(ld)<=4; out.add(tuple(M))
    print(len(S),[len(M) for M in out])
    fn='sets_q%d.json'%q; old=set(map(tuple,json.load(open(fn)))) if __import__('os').path.exists(fn) else set()
    json.dump(sorted(old|out),open(fn,'w'))
