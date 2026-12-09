import sys
from pysat.formula import CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
from pg import inc
p=int(sys.argv[1]); C=int(sys.argv[2]); sz=[int(a) for a in sys.argv[3].split(',')]
P,L=inc(p); N=len(P)
for s_ in sz:
    cnf=CNF(); top=N
    for l in L:
        cnf.append([i+1 for i in l])
        e=CardEnc.atmost([i+1 for i in l],bound=C,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
    e=CardEnc.equals(list(range(1,N+1)),bound=s_,top_id=top,encoding=EncType.seqcounter); cnf.extend(e.clauses)
    # symmetry: fix (0,0,1) in S? a cap set nonempty; PGL transitive on points
    cnf.append([1])
    with Cadical153(bootstrap_with=cnf.clauses) as so:
        r=so.solve()
        print(p,C,s_,r, [i for i in range(N) if so.get_model()[i]>0] if r else '',flush=True)
