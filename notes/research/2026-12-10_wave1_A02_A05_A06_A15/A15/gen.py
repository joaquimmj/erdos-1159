import sys, random, json, time
sys.path.insert(0,'/tmp/claude-0/s/421344227245/scratchpad/atk/A15')
from fol import pts
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Cadical153
def model(p,C,nmax,fix=None):
    P=pts(p); N=len(P)
    pool=IDPool(start_from=N+1)
    cnf=CNF()
    for l in P:
        on=[i+1 for i,z in enumerate(P) if (z[0]*l[0]+z[1]*l[1]+z[2]*l[2])%p==0]
        cnf.append(on)
        e=CardEnc.atmost(lits=on,bound=C,vpool=pool,encoding=EncType.seqcounter)
        cnf.extend(e.clauses)
    e=CardEnc.atmost(lits=list(range(1,N+1)),bound=nmax,vpool=pool,encoding=EncType.totalizer)
    cnf.extend(e.clauses)
    # fix a frame: (1,0,0),(0,1,0),(0,0,1),(1,1,1) are in S? not wlog. skip.
    return P,cnf
if __name__=="__main__":
    p=int(sys.argv[1]);C=int(sys.argv[2]);nmax=int(sys.argv[3]);K=int(sys.argv[4]);out=sys.argv[5]
    P,cnf=model(p,C,nmax)
    sols=[]
    t0=time.time()
    with Cadical153(bootstrap_with=cnf.clauses) as s:
        while len(sols)<K and time.time()-t0<600:
            if not s.solve(): break
            m=s.get_model()
            S=[P[i] for i in range(len(P)) if m[i]>0]
            sols.append(S)
            s.add_clause([-(i+1) for i in range(len(P)) if m[i]>0])
            print(len(sols),len(S),time.time()-t0,flush=True)
    json.dump({'p':p,'C':C,'sols':sols},open(out,'w'))
