from pg import *
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
import time
p=13; P=points(p); Ls=lines(p); C=4
for a,b in [(7,5),(4,1),(1,0),(0,4),(7,0),(2,3)]:
    on={x for x in P if (x[1]**2*x[2]-x[0]**3-a*x[0]*x[2]**2-b*x[2]**3)%p==0}
    off=[x for x in P if x not in on]; var={x:i+1 for i,x in enumerate(off)}; top=len(off); cl=[]
    ok=True
    for M in Ls.values():
        c=len(M&on); lits=[var[x] for x in M if x not in on]
        if c>C: ok=False
        if c==0: cl.append(lits)
        if C-c<len(lits):
            e=CardEnc.atmost(lits,bound=C-c,top_id=top,encoding=EncType.totalizer); top=max(top,e.nv); cl+=e.clauses
    t=time.time()
    with Solver(name='g4',bootstrap_with=cl) as s: r=s.solve()
    print(a,b,len(on),ok,r,round(time.time()-t,1),flush=True)
