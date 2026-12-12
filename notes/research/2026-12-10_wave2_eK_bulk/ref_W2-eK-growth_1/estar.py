import numpy as np, itertools
from scipy.optimize import milp,LinearConstraint,Bounds
def plane(p):
    P=np.array([(1,y,z) for y in range(p) for z in range(p)]+[(0,1,z) for z in range(p)]+[(0,0,1)])
    return P,((P@P.T)%p==0)
# PG(2,3), k=2
P,I=plane(3); N=13
exts=set()
for m in range(1<<N):
    x=np.array([(m>>i)&1 for i in range(N)])
    c=I.astype(int)@x
    if c.max()<=2: exts.add(frozenset(np.nonzero(c==0)[0]))
mins=[e for e in exts if not any(f<e for f in exts)]
print('arcs ext sets',len(exts),'minimal',len(mins),'min e',min(map(len,exts)))
best=None
for r in range(1,N+1):
    for F in itertools.combinations(range(N),r):
        Fs=set(F)
        if all(Fs & e for e in mins): best=r;break
    if best: break
print('e*(2)(PG(2,3)) =',best)
# PG(2,5), k=3: check for each line triple type whether some cap-3 T has Ext(T) subset of R
P,I=plane(5); N=31; Ii=I.astype(float)
def feasible(R):
    lo=np.array([0 if j in R else 1 for j in range(N)])
    r=milp(np.zeros(N),constraints=[LinearConstraint(Ii,lo,3)],integrality=np.ones(N),bounds=Bounds(0,1))
    return r.status==0
# concurrent: three lines through point 0 ; triangle: three lines not concurrent
lines_through0=[j for j in range(N) if I[j,0]]
conc=set(lines_through0[:3])
# triangle
for a,b,c in itertools.combinations(range(N),3):
    if not np.any(I[a]&I[b]&I[c]): tri={a,b,c};break
print('concurrent triple realizable:',feasible(conc),' triangle triple realizable:',feasible(tri))
# also check no pair realizable (e_3=3)
print('pair realizable:',feasible({0,1}))
