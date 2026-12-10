import sys, itertools, time
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
from pg import build
p=int(sys.argv[1])
P,idx,Lines,norm=build(p); N=len(P)
cnf=[]; top=N
frame=[idx[norm(v)] for v in [(1,0,0),(0,1,0),(0,0,1),(1,1,1)]]
for f in frame: cnf.append([f+1])
for L in Lines:
    v=[i+1 for i in L]
    e=CardEnc.atmost(v,bound=4,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf+=e.clauses
    top+=1; b=top
    for i,j in itertools.combinations(v,2): cnf.append([-i,-j,b])
    e=CardEnc.atleast(v,bound=4,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv)
    cnf+=[[-b]+c for c in e.clauses]
s=Cadical153(bootstrap_with=cnf)
# the line z=0 contains (1:0:0),(0:1:0) -> block: two more points (1:a:0),(1:b:0), 0<a<b
zl=[idx[norm((1,a,0))] for a in range(1,p)]
t=time.time(); found=False; n=0
for a,b in itertools.combinations(range(p-1),2):
    ass=[zl[a]+1,zl[b]+1]
    r=s.solve(assumptions=ass); n+=1
    if r:
        m=s.get_model(); S=[i for i in range(N) if m[i]>0]; print("SAT",len(S),S); found=True; break
print(p,"cases",n,"found" if found else "UNSAT all",round(time.time()-t,1),"s",flush=True)
