import sys,time,random
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from plane import *; from check import check
q=int(sys.argv[1]); sizes=[int(x) for x in sys.argv[2].split(',')]; K=int(sys.argv[3]); tl=float(sys.argv[4])
pts,lines=pg(q); N=len(pts)
for s in sizes:
    pool=IDPool(start_from=N+1); cls=[]
    for l in lines:
        lits=[P+1 for P in l]
        cls.append(lits)
        cls+=CardEnc.atmost(lits,bound=4,vpool=pool,encoding=EncType.seqcounter).clauses
    allv=list(range(1,N+1))
    cls+=CardEnc.equals(allv,bound=s,vpool=pool,encoding=EncType.totalizer).clauses
    # symmetry-ish: nothing
    t0=time.time(); sol=Cadical153(bootstrap_with=cls); n=0; res=set(); bad=[]
    while n<K and time.time()-t0<tl:
        import threading; tm=threading.Timer(max(1,tl-(time.time()-t0)),sol.interrupt); tm.start(); r=sol.solve_limited(expect_interrupt=True); tm.cancel()
        if r is None: break
        if not r: break
        m=sol.get_model(); S=[v-1 for v in m[:N] if v>0]
        c=check(q,lines,S); res.add((c[0],tuple(c[2]),c[4])); 
        if c[5]: bad.append(c)
        n+=1
        sol.add_clause([-(P+1) for P in S])
    st = 'UNSAT' if n==0 and time.time()-t0<tl else ('TIMEOUT' if n==0 else 'SAT')
    print(q,s,st,n,'%.1fs'%(time.time()-t0),sorted(res)[:6],'BAD',bad[:3],flush=True)
