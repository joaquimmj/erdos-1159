import sys, random, json
from pysat.formula import CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
from pgp import *
def gen(p,C,size,n,seed=0,exactcap=True,timeout=None):
    P,idx,Lines=build(p); N=len(P)
    rnd=random.Random(seed); perm=list(range(N)); rnd.shuffle(perm)  # var i+1 <-> point perm[i]
    inv={perm[i]:i for i in range(N)}
    cnf=CNF(); top=N
    for L in Lines:
        lits=[inv[i]+1 for i in L]
        cnf.append(lits)
        e=CardEnc.atmost(lits,bound=C,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
    e=CardEnc.equals(list(range(1,N+1)),bound=size,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
    s=Cadical153(bootstrap_with=cnf.clauses)
    sols=[]
    while len(sols)<n and s.solve():
        m=s.get_model(); Sv=[i for i in range(N) if m[i]>0]
        S=sorted(perm[i] for i in Sv)
        s.add_clause([-(i+1) for i in Sv])
        ld=loads(S,Lines)
        if exactcap and max(ld)!=C: continue
        sols.append(S)
    return sols
if __name__=="__main__":
    p,C,size,n=map(int,sys.argv[1:5]); seed=int(sys.argv[5]) if len(sys.argv)>5 else 0
    sols=gen(p,C,size,n,seed)
    json.dump(sols,open(f"g_p{p}_c{C}_s{size}.json","w")); print(len(sols))
