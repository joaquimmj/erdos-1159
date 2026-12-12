import sys, random
from pysat.formula import CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
from pg import inc
p=int(sys.argv[1]); C=int(sys.argv[2]); nsol=int(sys.argv[3]); seed=int(sys.argv[4]) if len(sys.argv)>4 else 0
P,L=inc(p); N=len(P)
cnf=CNF(); top=N
for l in L:
    cnf.append([i+1 for i in l])
    e=CardEnc.atmost([i+1 for i in l],bound=C,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
sols=[]
with Cadical153(bootstrap_with=cnf.clauses) as s:
    random.seed(seed)
    while len(sols)<nsol and s.solve(assumptions=[]):
        m=s.get_model(); S=[i for i in range(N) if m[i]>0]
        sols.append(S); s.add_clause([-(i+1) for i in S])
for S in sols: print(S)
