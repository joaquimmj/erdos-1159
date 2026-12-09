import sys, random
from pysat.formula import CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
from pgp import *
def solve(p,C,seed=0,size=None,extra=None):
    P,idx,Lines=build(p); N=len(P)
    cnf=CNF(); top=N
    for L in Lines:
        cnf.append([i+1 for i in L])
        e=CardEnc.atmost([i+1 for i in L],bound=C,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
    if size is not None:
        e=CardEnc.equals(list(range(1,N+1)),bound=size,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
    if extra: cnf.extend(extra)
    # random phase via random unit assumptions not good; shuffle by permuting point labels
    s=Cadical153(bootstrap_with=cnf.clauses)
    return s,P,Lines,N
if __name__=="__main__":
    p=int(sys.argv[1]); n=int(sys.argv[2])
    s,P,Lines,N=solve(p,4)
    sols=[]
    import json
    while len(sols)<n and s.solve():
        m=s.get_model(); S=[i for i in range(N) if m[i]>0]
        sols.append(S); s.add_clause([-(i+1) for i in S]+[ i+1 for i in range(N) if i not in set(S)][:0])
    json.dump(sols,open(f"cap4_p{p}.json","w"))
    from collections import Counter
    print(Counter(len(S) for S in sols))
