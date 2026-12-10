import itertools
from pg import incidence
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Cadical153
p=7;L=incidence(p);N=57
pool=IDPool(start_from=N+1);cnf=CNF()
for l in range(N):
    lits=[int(x)+1 for x in L[l]];cnf.append(lits)
    cnf.extend(CardEnc.atmost(lits,bound=4,vpool=pool,encoding=EncType.seqcounter).clauses)
cnf.extend(CardEnc.equals(list(range(1,N+1)),bound=12,vpool=pool,encoding=EncType.totalizer).clauses)
S=Cadical153(bootstrap_with=cnf.clauses);print(S.solve());m=S.get_model()
Sset={i for i in range(N) if m[i]>0};print(sorted(Sset))
lines=[set(map(int,L[l])) for l in range(N)]
loads=[len(l&Sset) for l in lines];print([loads.count(i) for i in range(6)])
D=[l for l in range(N) if loads[l] in (2,3)]
# D covers all points?
cov=set().union(*[lines[l] for l in D]);print('D covers',len(cov))
# does D contain a full pencil?
for P in range(N):
    if sum(1 for l in D if P in lines[l])==p+1: print('pencil at',P)
# minimal? each point essential
print('minimal',all(any(loads[l]==1 and P in lines[l] for l in range(N)) for P in Sset))
# points through which many D lines (dual line counts)
from collections import Counter
print(Counter(sum(1 for l in D if P in lines[l]) for P in range(N)))
