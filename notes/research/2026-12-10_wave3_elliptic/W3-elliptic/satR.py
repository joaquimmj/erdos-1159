import sys, time, json, numpy as np
sys.path.insert(0,'scratch/atk/W3-elliptic')
from ell import *
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

def build_cnf(inc,on,C,extra_forbid=None):
    ec=inc[:,on].sum(1)
    if ec.max()>C: return None,None,None
    off=np.nonzero(~on)[0]; var={int(q):i+1 for i,q in enumerate(off)}
    cls=[]; top=len(off)
    for l in range(inc.shape[0]):
        lits=[var[int(q)] for q in np.nonzero(inc[l]&~on)[0]]
        lo=max(1-int(ec[l]),0); hi=C-int(ec[l])
        if lo>0: cls.append(lits)
        if hi<len(lits):
            if hi==0: cls.extend([[-v] for v in lits])
            else:
                e=CardEnc.atmost(lits,bound=hi,top_id=top,encoding=EncType.seqcounter)
                top=max(top,e.nv); cls.extend(e.clauses)
    return cls,off,var

def feas(inc,on,C,solver='cadical153',budget=None):
    cls,off,var=build_cnf(inc,on,C)
    if cls is None: return 'capviol',None
    with Solver(name=solver,bootstrap_with=cls) as s:
        if budget:
            s.conf_budget(budget); r=s.solve_limited()
        else: r=s.solve()
        if r is None: return 'UNKNOWN',None
        if not r: return 'UNSAT',None
        m=s.get_model(); R=[int(q) for q in off if m[var[int(q)]-1]>0]
        return 'SAT',R

def verify(inc,on,R,C):
    S=np.nonzero(on)[0].tolist()+list(R)
    ld=inc[:,S].sum(1)
    return int(ld.min()),int(ld.max()),len(S)

if __name__=='__main__':
    p=int(sys.argv[1]); Cs=[int(c) for c in sys.argv[2].split(',')]
    budget=int(sys.argv[3]) if len(sys.argv)>3 else None
    P,inc=plane(p)
    out=[]
    t0=time.time()
    for lab,m in all_cubic_classes(p,P):
        res={}
        for C in Cs:
            t=time.time(); st,R=feas(inc,m,C,budget=budget)
            res[C]=(st,len(R) if R else None,round(time.time()-t,1))
            if st=='SAT':
                mn,mx,s=verify(inc,m,R,C); assert mn>=1 and mx<=C
                out.append({'p':p,'curve':[lab[0],lab[1],lab[2],lab[3]],'C':C,'R':R})
        print(p,lab,res,flush=True)
    json.dump(out,open(f'scratch/atk/W3-elliptic/sol_p{p}_{sys.argv[2].replace(",","-")}.json','w'))
    print('total %.0fs'%(time.time()-t0))
