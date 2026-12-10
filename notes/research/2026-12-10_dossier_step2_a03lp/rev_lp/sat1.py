import sys,time; sys.path.insert(0,'.')
from rlp import *
from controls_rev import check_set
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Cadical153
q=int(sys.argv[1]); s=int(sys.argv[2]); pts,lines=plane(q); N=len(pts)
pool=IDPool(start_from=N+1); cl=[[q*q+1],[q*q+2],[q*q+q+1],[1]]  # WLOG: 3 collinear pts on x=0 (PGL(2,q) 3-transitive on a line) + 1 off it (translations fixing x=0 pointwise); needs t3+t4>0, true since s>q+2
for L in lines:
    lits=[P+1 for P in L]; cl.append(lits)
    cl+=CardEnc.atmost(lits,4,vpool=pool,encoding=EncType.seqcounter).clauses
cl+=CardEnc.equals(list(range(1,N+1)),s,vpool=pool,encoding=EncType.totalizer).clauses
t0=time.time()
with Cadical153(bootstrap_with=cl) as sol:
    if sol.solve():
        S=[v-1 for v in sol.get_model() if 0<v<=N]
        print('q',q,'s',s,'SAT',round(time.time()-t0,1),flush=True); check_set(q,S,'  found')
    else: print('q',q,'s',s,'UNSAT',round(time.time()-t0,1),flush=True)
