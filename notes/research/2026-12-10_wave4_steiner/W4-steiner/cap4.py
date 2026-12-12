import sys, json, random
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
from pg import build
from collections import Counter
p=int(sys.argv[1]); nsol=int(sys.argv[2]); seed=int(sys.argv[3]) if len(sys.argv)>3 else 0
P,idx,Lines,norm=build(p); N=len(P)
cnf=[]; top=N
for L in Lines:
    v=[i+1 for i in L]; cnf.append(v)
    e=CardEnc.atmost(v,bound=4,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf+=e.clauses
s=Cadical153(bootstrap_with=cnf)
sols=[]
rng=random.Random(seed)
while len(sols)<nsol:
    assum=[ (i+1) if rng.random()<0.0 else -(i+1) for i in rng.sample(range(N),0)]
    if not s.solve(): break
    m=s.get_model(); S=[i for i in range(N) if m[i]>0]; sols.append(S)
    s.add_clause([-(i+1) for i in S])
json.dump(sols,open(f"cap4_p{p}_my.json","w")); print(Counter(len(S) for S in sols))
