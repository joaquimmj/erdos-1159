import sys; sys.path.insert(0,'.')
from rlp import *
from controls_rev import check_set
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Cadical153
import time
q=int(sys.argv[1]); pts,lines=plane(q); N=len(pts)
W=[s for s in range(1,N+1) if s*s-(4*q+5)*s+4*N<=0]
print('q',q,'window',W[0],W[-1],flush=True)
for s in W:
    pool=IDPool(start_from=N+1); cnf=CNF()
    for L in lines:
        lits=[P+1 for P in L]
        cnf.append(lits)
        cnf.extend(CardEnc.atmost(lits,4,vpool=pool,encoding=EncType.seqcounter).clauses)
    cnf.extend(CardEnc.equals(list(range(1,N+1)),s,vpool=pool,encoding=EncType.totalizer).clauses)
    # symmetry: fix nothing (keep it simple & sound)
    t0=time.time()
    with Cadical153(bootstrap_with=cnf.clauses) as sol:
        r=sol.solve()
        if r:
            m=set(v for v in sol.get_model() if 0<v<=N); S=[v-1 for v in m]
            print('s',s,'SAT',round(time.time()-t0,1),end=' ',flush=True); check_set(q,S,'  found')
        else: print('s',s,'UNSAT',round(time.time()-t0,1),flush=True)
