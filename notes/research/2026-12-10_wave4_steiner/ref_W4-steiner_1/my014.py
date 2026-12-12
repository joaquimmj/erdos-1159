import sys, itertools, time
from pysat.card import CardEnc, EncType
from pysat.solvers import Glucose4
p=int(sys.argv[1]); K=int(sys.argv[2]) if len(sys.argv)>2 else 4
def norm(v):
    v=[x%p for x in v]
    for k in range(3):
        if v[k]:
            inv=pow(v[k],p-2,p); return tuple((x*inv)%p for x in v)
P=sorted({norm(v) for v in itertools.product(range(p),repeat=3) if any(v)})
idx={x:i for i,x in enumerate(P)}
Lines=[[i for i,x in enumerate(P) if sum(a*b for a,b in zip(x,L))%p==0] for L in P]
assert len(P)==p*p+p+1 and all(len(L)==p+1 for L in Lines)
cnf=[];top=len(P)
for f in [(1,0,0),(0,1,0),(0,0,1),(1,1,1)]: cnf.append([idx[norm(f)]+1])
for L in Lines:
    v=[i+1 for i in L]
    # for each pair in S on L: at least K and at most K on L ; else <=1
    e=CardEnc.atmost(v,bound=K,top_id=top,encoding=EncType.totalizer); top=max(top,e.nv); cnf+=e.clauses
    top+=1;b=top
    for i,j in itertools.combinations(v,2): cnf.append([-i,-j,b])
    e=CardEnc.atleast(v,bound=K,top_id=top,encoding=EncType.totalizer); top=max(top,e.nv); cnf+=[[-b]+c for c in e.clauses]
t=time.time()
s=Glucose4(bootstrap_with=cnf); r=s.solve()
if r:
    m=s.get_model(); S=[i for i in range(len(P)) if m[i]>0]
    loads=sorted({len(set(L)&set(S)) for L in Lines})
    print(p,K,"SAT",len(S),loads)
else: print(p,K,"UNSAT",round(time.time()-t,1))
