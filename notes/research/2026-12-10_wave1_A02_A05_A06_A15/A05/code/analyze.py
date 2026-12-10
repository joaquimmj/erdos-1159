import sys, json
from pg import incidence
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Cadical153
def find(p,s,extra=None):
    L=incidence(p); N=p*p+p+1
    pool=IDPool(start_from=N+1); cnf=CNF()
    for l in range(N):
        lits=[int(x)+1 for x in L[l]]; cnf.append(lits)
        cnf.extend(CardEnc.atmost(lits,bound=4,vpool=pool,encoding=EncType.seqcounter).clauses)
    cnf.extend(CardEnc.equals(list(range(1,N+1)),bound=s,vpool=pool,encoding=EncType.totalizer).clauses)
    S=Cadical153(bootstrap_with=cnf.clauses)
    sols=[]
    while S.solve() and len(sols)<(extra or 1):
        m=S.get_model(); Sset=[i for i in range(N) if m[i]>0]; sols.append(Sset)
        S.add_clause([-(i+1) for i in Sset])
    return L,sols
def check(p,L,Sset):
    N=p*p+p+1; inS=[0]*N
    for i in Sset: inS[i]=1
    s=len(Sset)
    load=[sum(inS[x] for x in L[l]) for l in range(N)]
    assert min(load)>=1 and max(load)<=4
    ptl=[[] for _ in range(N)]
    for l in range(N):
        for x in L[l]: ptl[x].append(l)
    D=[l for l in range(N) if load[l] in (2,3)]
    f=len(D)
    ok=True
    for P in range(N):
        W=sum(load[l]-1 for l in ptl[P] if load[l] in (2,3))
        exp=(s-1) if inS[P] else (s-p-1)
        if (W-exp)%3: ok=False
    cls='A' if (s-(1-p))%3==0 else ('B' if (s-1)%3==0 else 'C')
    Dset=set(D)
    pencils=[P for P in range(N) if all(l in Dset for l in ptl[P])]
    uncovered_out=sum(1 for P in range(N) if not inS[P] and not any(l in Dset for l in ptl[P]))
    holes=sum(1 for P in range(N) if inS[P] and not any(l in Dset for l in ptl[P]))
    t2=sum(1 for l in D if load[l]==2); t3=f-t2
    return dict(p=p,s=s,cls=cls,t2=t2,t3=t3,f=f,congr_ok=ok,pencil_pts=len(pencils),unc_out=uncovered_out,holes=holes)
if __name__=='__main__':
    p=int(sys.argv[1]); k=int(sys.argv[3]) if len(sys.argv)>3 else 3
    for s in [int(x) for x in sys.argv[2].split(',')]:
        L,sols=find(p,s,k)
        for S in sols: print(check(p,L,S),flush=True)
