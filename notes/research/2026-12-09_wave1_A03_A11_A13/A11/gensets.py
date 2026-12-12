import sys, random
from pysat.formula import CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
from pg import inc
p=int(sys.argv[1]); C=int(sys.argv[2]); s_=int(sys.argv[3]); nsol=int(sys.argv[4]); seed=int(sys.argv[5])
P,L=inc(p); N=len(P)
random.seed(seed)
cnf=CNF(); top=N
for l in L:
    cnf.append([i+1 for i in l])
    if C<p+1:
        e=CardEnc.atmost([i+1 for i in l],bound=C,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
e=CardEnc.equals(list(range(1,N+1)),bound=s_,top_id=top,encoding=EncType.seqcounter); cnf.extend(e.clauses)
out=0
with Cadical153(bootstrap_with=cnf.clauses) as so:
    tries=0
    while out<nsol and tries<200:
        tries+=1
        assum=[ (i+1) if random.random()<0.5 else -(i+1) for i in random.sample(range(N),N//6)]
        if so.solve(assumptions=assum):
            m=so.get_model(); S=[i for i in range(N) if m[i]>0]
            # minimality check
            Ss=set(S)
            if all(any(len(Ss.intersection(l))==1 and q in l for l in L) for q in S):
                print(S,flush=True); out+=1
                so.add_clause([-(i+1) for i in S])
