import sys, time, math
from pg import incidence
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Cadical153
p=int(sys.argv[1]); sizes=[int(x) for x in sys.argv[2].split(',')]; tl=float(sys.argv[3]) if len(sys.argv)>3 else 60
L=incidence(p); N=p*p+p+1
def solve(s):
    pool=IDPool(start_from=N+1); cnf=CNF()
    for l in range(N):
        lits=[int(x)+1 for x in L[l]]
        cnf.append(lits)
        cnf.extend(CardEnc.atmost(lits,bound=4,vpool=pool,encoding=EncType.seqcounter).clauses)
    cnf.extend(CardEnc.equals(list(range(1,N+1)),bound=s,vpool=pool,encoding=EncType.totalizer).clauses)
    # symmetry: line 0 contains a point; WLOG point 0... (PGL transitive on points) assume point index 0 in S
    cnf.append([1])
    S=Cadical153(bootstrap_with=cnf.clauses)
    t=time.time(); r=S.solve(); 
    m=S.get_model() if r else None
    return r,time.time()-t,m
for s in sizes:
    r,t,m=solve(s)
    if r:
        Sset=[i for i in range(N) if m[i]>0]
        loads=[sum(1 for x in L[l] if m[x]>0) for l in range(N)]
        tt=[loads.count(i) for i in range(6)]
        print(p,s,'SAT',round(t,1),'t=',tt,'s mod3',s%3,flush=True)
    else: print(p,s,'UNSAT',round(t,1),flush=True)
