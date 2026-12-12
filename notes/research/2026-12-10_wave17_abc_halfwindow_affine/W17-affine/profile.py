# for AG(2,q): for each size s near 2q-1, minimal max line load L such that a blocking set of size s with max load <= L exists
import sys,time
from pysat.formula import CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
from ag import ag_lines
def feas(q,s,Lc,tl=60):
    L=ag_lines(q); n=q*q; cnf=CNF(); top=n
    for l in L:
        lits=[x+1 for x in l]; cnf.append(lits)
        if Lc<q:
            e=CardEnc.atmost(lits,bound=Lc,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
    e=CardEnc.equals(list(range(1,n+1)),bound=s,top_id=top,encoding=EncType.seqcounter); cnf.extend(e.clauses)
    cnf.append([1]); cnf.append([q+1])  # (0,0),(1,0) in S : valid as some line has >=2 points
    S=Solver(name='cadical195',bootstrap_with=cnf.clauses)
    r=S.solve()
    return r,([v-1 for v in S.get_model() if 0<v<=n] if r else None)
q=int(sys.argv[1]); smax=int(sys.argv[2])
for s in range(2*q-1,smax+1):
    best=None
    for Lc in range(2,q+1):
        if s*s-(Lc*q+Lc+1)*s+Lc*(q*q+q)>0: continue  # counting: infeasible
        t=time.time(); r,_=feas(q,s,Lc)
        if r: best=Lc; break
    print('q',q,'s',s,'min maxload',best,flush=True)
