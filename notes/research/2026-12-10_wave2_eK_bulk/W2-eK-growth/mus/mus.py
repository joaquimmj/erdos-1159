# Find a minimal family F of lines of PG(2,p) that cannot be blocked by any set T with cap k
# (every line of the plane has <= k points of T). Deletion-based MUS over blocking clauses.
# usage: mus.py p k seed timeout_total
import sys, random, time
sys.path.insert(0,'scratch/atk/W2-eK-growth')
from singer import singer
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
p,k,seed,TT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4])
N,D=singer(p); lines=[[(d+j)%N for d in D] for j in range(N)]
top=N; hard=[]
for L in lines:
    enc=CardEnc.atmost(lits=[x+1 for x in L],bound=k,top_id=top,encoding=EncType.seqcounter); top=enc.nv; hard+=enc.clauses
sel=[top+1+j for j in range(N)]
s=Solver(name='cd19',bootstrap_with=hard)
for j,L in enumerate(lines): s.add_clause([-sel[j]]+[x+1 for x in L])
t0=time.time()
assert not s.solve(assumptions=sel), "cap-k blocking set exists"
core=set(abs(v)-top-1 for v in s.get_core())
print("initial core",len(core),flush=True)
rng=random.Random(seed); F=sorted(core); rng.shuffle(F)
cur=set(F); i=0
for j in F:
    if time.time()-t0>TT: print("timeout; not minimal"); break
    trial=[sel[x] for x in cur if x!=j]
    if s.solve(assumptions=trial):   # SAT -> j necessary
        continue
    c=set(abs(v)-top-1 for v in s.get_core()); cur=c if len(c)<len(cur) else cur-{j}
print(f"p={p} k={k} seed={seed} |F|={len(cur)} minimal={time.time()-t0<=TT} t={time.time()-t0:.1f}")
print("F",*sorted(cur))
