import sys, random, json, time
sys.path.insert(0,'.')
from gf import PG
from ortools.sat.python import cp_model
def find(G,smin,smax,seed,tl=30,fix=None):
    m=cp_model.CpModel(); x=[m.NewBoolVar('x%d'%i) for i in range(G.N)]
    for l in G.L:
        m.Add(sum(x[i] for i in l)>=1); m.Add(sum(x[i] for i in l)<=4)
    m.Add(sum(x)>=smin); m.Add(sum(x)<=smax)
    rnd=random.Random(seed)
    m.Minimize(sum(rnd.randint(0,5)*x[i] for i in range(G.N)))
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=2; s.parameters.random_seed=seed
    r=s.Solve(m)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE): return [i for i in range(G.N) if s.Value(x[i])]
    return None
def minimalize(G,S,seed):
    rnd=random.Random(seed); S=list(S); rnd.shuffle(S); cur=set(S)
    ld=G.loads(cur)
    for P in S:
        if all(ld[j]>=2 for j in G.ptlines[P]):
            cur.remove(P)
            for j in G.ptlines[P]: ld[j]-=1
    return sorted(cur)
if __name__=='__main__':
    q=int(sys.argv[1]); nruns=int(sys.argv[2]); G=PG(q)
    lo=int(sys.argv[3]); hi=int(sys.argv[4]); tl=float(sys.argv[5]) if len(sys.argv)>5 else 20
    out=set(); t0=time.time()
    for r in range(nruns):
        smin=random.Random(r).randint(lo,hi); 
        S=find(G,smin,hi+6,r,tl)
        if S is None: print('none',r,smin,flush=True); continue
        for k in range(3):
            M=minimalize(G,S,100*r+k); ld=G.loads(M); assert min(ld)>=1 and max(ld)<=4
            out.add(tuple(M))
        print(r,len(S),[len(M) for M in [S]],len(out),round(time.time()-t0),flush=True)
    json.dump(sorted(out),open('sets_q%d.json'%q,'w'))
    from collections import Counter
    print(Counter(len(S) for S in out))
