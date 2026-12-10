import sys,time,json; sys.path.insert(0,'scratch/atk/W3-elliptic')
from sym import *
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
def run(p,a,b,C,mats,P,inc,budget,solver='cadical153'):
    on=embedded_cubic(a,b,p,None,P)
    orbs,lab=orbits(P,mats,p)
    ec=inc[:,on].sum(1)
    if ec.max()>C: return 'capviol',None
    off=[k for k,o in enumerate(orbs) if not on[o[0]]]; var={k:i+1 for i,k in enumerate(off)}
    rows=set(); cls=[]; top=len(off)
    for l in range(inc.shape[0]):
        pts=np.nonzero(inc[l]&~on)[0]
        lits=tuple(sorted(var[int(lab[q])] for q in pts))
        key=(lits,int(ec[l]))
        if key in rows: continue
        rows.add(key)
        lo=max(1-int(ec[l]),0); hi=C-int(ec[l])
        if lo>0: cls.append(sorted(set(lits)))
        if hi<len(lits):
            if hi==0: cls.extend([[-v] for v in set(lits)]); continue
            # literal with multiplicity > hi must be false
            from collections import Counter
            cnt=Counter(lits)
            for v,c in cnt.items():
                if c>hi: cls.append([-v])
            e=CardEnc.atmost(list(lits),bound=hi,top_id=top,encoding=EncType.totalizer)
            top=max(top,e.nv); cls.extend(e.clauses)
    with Solver(name=solver,bootstrap_with=cls) as s:
        s.conf_budget(budget); r=s.solve_limited()
        if r is None: return 'UNKNOWN',None
        if not r: return 'UNSAT',None
        m=s.get_model(); R=[x for k in off if m[var[k]-1]>0 for x in orbs[k]]
        S=np.nonzero(on)[0].tolist()+R; ld=inc[:,S].sum(1)
        assert ld.min()>=1 and ld.max()<=C, (ld.min(),ld.max())
        return 'SAT',R
if __name__=='__main__':
    p=int(sys.argv[1]); C=int(sys.argv[2]); budget=int(sys.argv[3]); which=sys.argv[4]  # e.g. "0,11;0,15"
    P,inc=plane(p)
    for ab in which.split(';'):
        a,b=map(int,ab.split(','))
        mats=sym_group(a,b,p); t=time.time()
        st,R=run(p,a,b,C,mats,P,inc,budget)
        print(p,C,(a,b),'|H|',len(mats),st,len(R) if R else '','%.1fs'%(time.time()-t),flush=True)
        if st=='SAT':
            S=sorted(np.nonzero(embedded_cubic(a,b,p,None,P))[0].tolist()+R)
            json.dump({'p':p,'C':C,'a':a,'b':b,'H':len(mats),'S':S},open(f'scratch/atk/W3-elliptic/symsat_p{p}_C{C}_{a}_{b}.json','w'))
