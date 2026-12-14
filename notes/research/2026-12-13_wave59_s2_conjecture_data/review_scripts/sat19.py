import json, sys, time
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Cadical153
A=json.load(open('A219.json')); M=219
pool=IDPool(start_from=M+1); cnf=CNF()
for j in range(M):
    lits=[]
    for c in range(M):
        lits += [c+1]*A[(c-j)%M]
    cnf.append(sorted(set(lits)))
    cnf.extend(CardEnc.atmost(lits=lits,bound=4,vpool=pool,encoding=EncType.seqcounter).clauses)
cnf.append([1])  # coset 0 in X (translation symmetry)
t=time.time()
with Cadical153(bootstrap_with=cnf.clauses) as s:
    r=s.solve()
    print("SAT" if r else "UNSAT", round(time.time()-t,1))
    if r:
        X=[v-1 for v in s.get_model() if 0<v<=M]; print(X)
