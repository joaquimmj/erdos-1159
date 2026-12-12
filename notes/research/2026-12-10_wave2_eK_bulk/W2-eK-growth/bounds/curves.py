# Explicit algebraic upper bounds on e_K(PG(2,p)):
#  K=3: elliptic cubics y^2 z = x^3 + a x z^2 + b z^3 (best over a,b)
#  K=4: union of two conics (random pairs, best), K=5: conic+cubic, K=6: two cubics / three conics.
import numpy as np, sys, itertools, random
def pts(p):
    P=[]
    for x in range(p):
        for y in range(p): P.append((x,y,1))
    for x in range(p): P.append((x,1,0))
    P.append((1,0,0)); return np.array(P,dtype=np.int64)
def load(S,Lmat,p):  # S: array of points; returns per-line count
    return ((Lmat@S.T)%p==0).sum(axis=1)
def cubic(p,a,b,P):
    x,y,z=P[:,0],P[:,1],P[:,2]
    return P[(y*y*z - x**3 - a*x*z*z - b*z**3)%p==0]
def conic(p,M,P):
    v=np.einsum('ni,ij,nj->n',P,M,P)%p; return P[v==0]
p=int(sys.argv[1]); trials=int(sys.argv[2]); rng=random.Random(1)
P=pts(p); L=P.copy(); N=len(P)
best={}; bestS={}
def rec(K,S):
    S=np.unique(S,axis=0); l=load(S,L,p)
    if l.max()>K: return
    e=int((l==0).sum())
    if K not in best or e<best[K]: best[K]=e; bestS[K]=S
cubs=[]
for a in range(p):
    for b in range(p):
        if (4*a**3+27*b*b)%p==0: continue
        C=cubic(p,a,b,P); cubs.append(C); rec(3,C)
def rconic():
    while True:
        A=np.array([[rng.randrange(p) for _ in range(3)] for _ in range(3)])
        A=(A+A.T)%p
        if round(np.linalg.det(A))%p!=0: return conic(p,A,P)
cons=[rconic() for _ in range(trials)]
for i in range(trials):
    rec(4,np.vstack([cons[i],cons[(i+1)%trials]]))
    rec(5,np.vstack([cons[i],cubs[rng.randrange(len(cubs))]]))
    rec(6,np.vstack([cubs[rng.randrange(len(cubs))],cubs[rng.randrange(len(cubs))]]))
    rec(6,np.vstack([cons[i],cons[(i+1)%trials],cons[(i+2)%trials]]))
print(p,N," ".join(f"K{K}:{best[K]}({best[K]/N:.3f})" for K in sorted(best)))

sys.path.insert(0,'scratch/atk/W2-eK-growth')
from singer2 import singer_full, norm
Ns,Ds,idx=singer_full(p)
for K,S in bestS.items():
    open(f'scratch/atk/W2-eK-growth/bounds/curve_p{p}_K{K}.txt','w').write(" ".join(str(idx[norm(tuple(int(c) for c in v),p)]) for v in S)+"\n")
