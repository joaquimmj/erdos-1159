import sys, itertools, time
import numpy as np
from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
from type1j4 import check
def inc(p):
    pts=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    A=np.array(pts); M=((A@A.T)%p==0)
    return [[int(v) for v in np.nonzero(M[l])[0]] for l in range(len(pts))]
def solve(p,j,s,minimal,tl):
    Ls=inc(p); N=len(Ls); pool=IDPool(start_from=N+1); cnf=CNF()
    x=lambda P:int(P)+1
    forbid = 3 if j==2 else 2
    for L in Ls:
        cnf.append([x(P) for P in L])
        for cl in CardEnc.atmost([x(P) for P in L],4,vpool=pool,encoding=EncType.seqcounter).clauses: cnf.append(cl)
        for T in itertools.combinations(L,forbid):
            rest=[x(P) for P in L if P not in T]
            cnf.append([-x(P) for P in T]+rest)
    for cl in CardEnc.equals([x(P) for P in range(N)],s,vpool=pool,encoding=EncType.seqcounter).clauses: cnf.append(cl)
    # symmetry: line 0 is a 4-line containing its first three points
    L0=Ls[0]
    for P in L0[:3]: cnf.append([x(P)])
    if minimal:
        # each point of S has a tangent: x_P -> OR_l∋P t_l ; t_l -> line l has load exactly 1 -> no other point
        for P in range(N):
            ts=[]
            for li,L in enumerate(Ls):
                if P in L:
                    t=pool.id(('t',li,P)); ts.append(t)
                    for Q in L:
                        if Q!=P: cnf.append([-t,-x(Q)])
            cnf.append([-x(P)]+ts)
    S=Cadical153(bootstrap_with=cnf.clauses)
    r=S.solve()
    m=S.get_model() if r else None
    sol=[P for P in range(N) if m and m[P]>0]
    return r,sol
if __name__=='__main__':
  p=int(sys.argv[1]); j=int(sys.argv[2]); minimal=int(sys.argv[3])
  for s in range(p+2,4*p+5):
      r=check(p,s,j,bool(minimal))
      if not (r and r[0] is True): continue
      t=time.time(); res,sol=solve(p,j,s,minimal,0)
      print(p,(1,j,4),'s=',s,'SAT' if res else 'UNSAT',round(time.time()-t,1),sol if res else '',flush=True)
  