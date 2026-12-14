import sys; sys.path.insert(0,'.')
from hj import *
import time
def constrA(F, e=1):
    Q=F.p**e
    sub=set()
    # (Q-1)-th powers
    for a in range(1,F.q): sub.add(F.powe(a,Q-1))
    nu=next(a for a in range(1,F.q) if a not in sub)
    pts=[(x,F.powe(x,Q),1) for x in range(F.q)]+[(x,int(F.mul(nu,F.powe(x,Q))),1) for x in range(F.q)]+[(0,1,0)]
    return sorted(set(pts))
for (p,r) in ((3,2),(3,3),(3,4),(5,2),(5,3),(7,2)):
    F=GF(p,r); pts=constrA(F)
    t=time.time()
    ll=line_loads(F,normalise(F,np.array(pts))[0]) if F.q<=81 else None
    st=obstruction(F,pts,want_rank=(F.q<=27))
    print("A(%d,%d,1) q=%d loads=%s"%(p,r,F.q,None if ll is None else ll.tolist()), st, round(time.time()-t,1),flush=True)
