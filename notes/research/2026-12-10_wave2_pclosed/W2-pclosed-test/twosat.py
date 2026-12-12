import sys
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
from fol import Field,pg
q=int(sys.argv[1]); smax=int(sys.argv[2]); F=Field(q); pts,idx,lines=pg(F); N=len(pts)
ptl=[[li for li,L in enumerate(lines) if i in L] for i in range(N)]
l0=0; R1,R2=lines[l0][0],lines[l0][1]
cl=[]; top=N
for L in lines: cl.append([i+1 for i in L])
for i in lines[l0]:
    cl.append([i+1] if i in (R1,R2) else [-(i+1)])
for R in (R1,R2):
    for li in ptl[R]:
        if li==l0: continue
        cl.append([j+1 for j in lines[li] if j!=R])
e=CardEnc.atmost(list(range(1,N+1)),bound=smax,top_id=top,encoding=EncType.seqcounter); cl+=e.clauses
s=Cadical153(bootstrap_with=cl); r=s.solve()
print('q',q,'s<=',smax,'SAT (counterexample)' if r else 'UNSAT')
if r: m=s.get_model(); print(sum(1 for i in range(N) if m[i]>0))
