import sys,time
import numpy as np
from pysat.card import CardEnc, EncType
from pysat.formula import CNF
from pysat.solvers import Solver
sys.path.insert(0,'/tmp/claude-0/s/421344227245/scratchpad/atk/A02/code')
from curveplus import setup, curve_points

def classes(p):
    seen=set(); reps=[]
    for a in range(p):
        for b in range(p):
            if (4*a**3+27*b*b)%p==0 or (a,b) in seen: continue
            orb={((u**4*a)%p,(u**6*b)%p) for u in range(1,p)}
            seen|=orb; reps.append((a,b))
    return reps

def sat_feas(on,inc,C,timeout=None,solver='cd15',budget=None):
    curvecnt=inc[:,on].sum(axis=1)
    if curvecnt.max()>C: return 'capviol',None
    off=np.nonzero(~on)[0]; var={int(q):i+1 for i,q in enumerate(off)}
    cnf=CNF(); top=len(off)
    for l in range(inc.shape[0]):
        lits=[var[int(q)] for q in np.nonzero(inc[l]&~on)[0]]
        lo=max(1-int(curvecnt[l]),0); hi=C-int(curvecnt[l])
        if lo>0:
            cnf.append(lits)
        if hi<len(lits):
            e=CardEnc.atmost(lits,bound=hi,top_id=top,encoding=EncType.seqcounter)
            top=max(top,e.nv); cnf.extend(e.clauses)
    with Solver(name=solver,bootstrap_with=cnf.clauses) as s:
        if budget: s.conf_budget(budget); r=s.solve_limited()
        else: r=s.solve()
        if r is None: return 'UNKNOWN',None
        if r:
            m=s.get_model(); E=[int(q) for q in off if m[var[int(q)]-1]>0]
            return 'SAT',E
        return 'UNSAT',None

if __name__=='__main__':
    p=int(sys.argv[1]); C=int(sys.argv[2])
    N,Cc,inc=setup(p)
    reps=classes(p)
    print('classes',len(reps),flush=True)
    t0=time.time()
    for a,b in reps:
        on=curve_points(Cc,p,a,b); t=time.time()
        st,E=sat_feas(on,inc,C,budget=int(sys.argv[3]) if len(sys.argv)>3 else None)
        print(a,b,int(on.sum()),st,(len(E) if E else ''),'%.1fs'%(time.time()-t),flush=True)
        if st=='SAT':
            S=sorted(np.nonzero(on)[0].tolist()+E)
            loads=inc[:,S].sum(axis=1); print(' verify',loads.min(),loads.max(),len(S),S,flush=True)
    print('total %.0fs'%(time.time()-t0))
