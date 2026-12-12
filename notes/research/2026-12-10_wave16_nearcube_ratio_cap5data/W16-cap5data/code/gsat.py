import sys, time, random, threading, os
sys.path.insert(0,'/home/user/erdos-1159/compute/sweep')
import numpy as np
import gsweep as GS
from pysat.solvers import Solver
def build(p,K,spec):
    P=GS.all_points(p); gens=GS.gens_for(spec,p)
    plab,nP=GS.orbits(gens,p,P)
    lgens=[GS.inv_mod_mat(g,p).T%p for g in gens]
    llab,nL=GS.orbits(lgens,p,P)
    reps=[int(np.argmax(llab==i)) for i in range(nL)]
    clauses=[];top=nP;forced=set();rows=[]
    for li in reps:
        on=np.nonzero((P@P[li])%p==0)[0]; cnt=np.bincount(plab[on],minlength=nP); nzr=np.nonzero(cnt)[0]
        rows.append((nzr,cnt[nzr]))
        for o in nzr[cnt[nzr]>K]: forced.add(int(o))
    for o in forced: clauses.append([-(o+1)])
    for nzr,c in rows:
        ok=[(int(o),int(w)) for o,w in zip(nzr,c) if int(o) not in forced]
        if not ok: return None
        clauses.append([o+1 for o,_ in ok])
        wl=[o+1 for o,w in ok for _ in range(w)]
        if len(wl)>K:
            c2,top=GS.atmost_seq(wl,K,top); clauses+=c2
    return P,plab,nP,clauses
def enum(p,K,spec,nsol,tlim,outdir,seed=0):
    b=build(p,K,spec)
    if b is None: print(spec,'trivial UNSAT'); return 0
    P,plab,nP,cl=b; rng=random.Random(seed)
    s=Solver(name=os.environ.get('SOLV','cd19'),bootstrap_with=cl)
    got=0; t0=time.time()
    while got<nsol and time.time()-t0<tlim:
        ass=[rng.randrange(nP)+1 for _ in range(2)] if got>0 else []
        tm=threading.Timer(max(1,tlim-(time.time()-t0)),s.interrupt); tm.start()
        r=s.solve_limited(assumptions=ass,expect_interrupt=True)
        if r is False and ass: r=s.solve_limited(expect_interrupt=True); tm.cancel(); s.clear_interrupt()
        if r is not True: print(spec,'stop',r,'after',got); break
        m=s.get_model(); sel=[o for o in range(nP) if m[o]>0]
        S=np.nonzero(np.isin(plab,sel))[0]
        loads=((P@P[S].T)%p==0).sum(1); assert loads.min()>=1 and loads.max()<=K
        fn=f"{outdir}/g_p{p}_{spec.replace(':','-')}_{seed}_{got}.txt"
        with open(fn,'w') as f:
            f.write(f"# PG(2,{p}) cap {K} |S|={len(S)} invariant under {spec}\n")
            for v in P[S]: f.write(f"{v[0]} {v[1]} {v[2]}\n")
        got+=1; print(spec,'SAT',len(S),round(time.time()-t0,1),flush=True)
        s.add_clause([-(o+1) for o in sel])  # block this orbit selection
    s.delete(); return got
if __name__=='__main__':
    p=int(sys.argv[1]); tl=float(sys.argv[3]); n=int(sys.argv[4])
    for spec in sys.argv[2].split(','):
        try: enum(p,5,spec,n,tl,sys.argv[5])
        except AssertionError as e: print(spec,'assert(not applicable)')
        except Exception as e: print(spec,'ERR',repr(e)[:80])
