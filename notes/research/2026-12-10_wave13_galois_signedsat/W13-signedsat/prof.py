import sys,time
sys.path.insert(0,'.')
import cnfsig
from cnfsig import build
from gen_cube import plane
from pysat.solvers import Solver
def run(p,a,prof,tl):
    q=p
    cnf,pts,lines,val=build(p,'A',sizes=(2*q+1+a,2*q+1+a))
    pts_,idx,_=plane(p)
    x=idx[(0,0,1)]
    def lt(P,Q): return [j for j,L in enumerate(lines) if idx[P] in L and idx[Q] in L][0]
    lA,lB,lC=lt((0,0,1),(1,0,0)),lt((0,0,1),(0,1,0)),lt((0,0,1),(1,1,0))
    # exact counts on lA,lB,lC via fresh counters
    for j,tv in zip((lA,lB,lC),prof):
        lits=[i+1 for i in lines[j] if i!=x]
        g=cnf.counter(lits,tv+1)
        cnf.add([g[tv-1]]); cnf.add([-g[tv]])
    t=time.time()
    s=Solver(name='cadical195',bootstrap_with=cnf.cl)
    import threading
    timer=threading.Timer(tl,lambda: s.interrupt()); timer.start()
    r=s.solve_limited(expect_interrupt=True); timer.cancel()
    dt=time.time()-t
    res={True:'SAT',False:'UNSAT',None:'TIMEOUT'}[r]
    extra=''
    if r:
        mdl=s.get_model(); T=[i for i in range(len(pts)) if mdl[i]>0]
        sol={i:1 for i in T}; sol.update(val)
        ok=all(1<=sum(sol.get(i,0) for i in L)<=4 for L in lines)
        extra=f"check {ok} T={[pts[i] for i in T]}"
    print(p,a,prof,res,round(dt,1),extra,flush=True)
if __name__=="__main__":
    p=int(sys.argv[1]);a=int(sys.argv[2]);prof=tuple(int(v) for v in sys.argv[3].split(','));tl=float(sys.argv[4])
    run(p,a,prof,tl)
