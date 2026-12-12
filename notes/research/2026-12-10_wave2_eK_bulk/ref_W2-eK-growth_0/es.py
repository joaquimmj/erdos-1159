# check: for each type of line triple T in PG(2,5) (concurrent / triangle), exists set with <=3 pts per line, meeting all lines outside T
from pysat.card import CardEnc, EncType
from pysat.solvers import Glucose4
from pysat.formula import IDPool
p=5
pts=[]
for a in range(p):
  for b in range(p): pts.append((1,a,b))
for b in range(p): pts.append((0,1,b))
pts.append((0,0,1))
lines=pts
inc=[[i for i,x in enumerate(pts) if sum(L[k]*x[k] for k in range(3))%p==0] for L in lines]
def concurrent(T):
  return any(all(j in inc[l] for l in T) for j in range(len(pts)))
import itertools
done={}
for T in itertools.combinations(range(len(lines)),3):
  typ=concurrent(T)
  if typ in done: continue
  pool=IDPool(start_from=len(pts)+1); cl=[]
  for li,L in enumerate(inc):
    v=[j+1 for j in L]
    cl+=CardEnc.atmost(v,3,vpool=pool,encoding=EncType.seqcounter).clauses
    if li not in T: cl.append(v)
  s=Glucose4(bootstrap_with=cl); r=s.solve(); done[typ]=r; print("concurrent" if typ else "triangle", r)
