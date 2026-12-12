import sys, itertools, time
from pysat.formula import CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
from pg import build
p=int(sys.argv[1]); types=[int(x) for x in sys.argv[2].split(',')]  # allowed loads
P,idx,Lines,norm=build(p); N=len(P)
cnf=[]; top=N
frame=[idx[norm(v)] for v in [(1,0,0),(0,1,0),(0,0,1),(1,1,1)]]
for f in frame: cnf.append([f+1])
for L in Lines:
    v=[i+1 for i in L]
    # forbid loads not in types, for loads 0..5 via: atmost max(types)
    mx=max(types)
    e=CardEnc.atmost(v,bound=mx,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf+=e.clauses
    # forbid each load k in 1..mx not in types: for each k-subset? too many. use pairs trick for types {0,1,4}:
    top+=1; b=top
    for i,j in itertools.combinations(v,2): cnf.append([-i,-j,b])
    e=CardEnc.atleast(v,bound=mx,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv)
    cnf+=[[-b]+c for c in e.clauses]
    if 0 not in types: cnf.append(v)
s=Cadical153(bootstrap_with=cnf)
t=time.time(); r=s.solve(); print(p,types,"SAT" if r else "UNSAT",round(time.time()-t,1),"s")
if r:
    m=s.get_model(); S=[i for i in range(N) if m[i]>0]; print(len(S),S)
    loads=sorted(set(sum(1 for i in L if i in set(S)) for L in Lines)); print("loads",loads)
