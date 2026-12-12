# Counterexample to Lemma 2 as stated (no hypothesis 3x in kappa+H, no D<=Km).
import sys, itertools
sys.path.insert(0,'scratch/atk/W5-medial')
from med_exact import optable
def ec(p,a,b):
    pts=[None]+[(x,y) for x in range(p) for y in range(p) if (y*y-(x**3+a*x+b))%p==0]
    return pts
def add(P,Q,p,a):
    if P is None: return Q
    if Q is None: return P
    if P[0]==Q[0] and (P[1]+Q[1])%p==0: return None
    if P==Q: l=(3*P[0]*P[0]+a)*pow(2*P[1],p-2,p)%p
    else: l=(Q[1]-P[1])*pow(Q[0]-P[0],p-2,p)%p
    x=(l*l-P[0]-Q[0])%p; return (x,(l*(P[0]-x)-P[1])%p)
for p in (101,103,107,109,113):
  for a in range(1,p):
    b=1
    if (4*a**3+27*b*b)%p==0: continue
    E=ec(p,a,b); N=len(E)
    two=[P for P in E if P is not None and P[1]==0]
    if N%2 or len(two)!=1: continue
    H=set(add(P,P,p,a) for P in E)   # 2E, index 2
    assert len(H)==N//2
    x=next(P for P in E if P not in H)
    R=[ (P[0],P[1],1) for P in E if P not in H]  # coset x+H, avoid O (O in H)
    op,loads=optable(p,R); m=len(R)
    good=0
    for X,Y,Z,W in itertools.product(range(m),repeat=4):
        s=op[X,Y];t=op[Z,W];u=op[X,Z];v=op[Y,W]
        if min(s,t,u,v)<0: continue
        e1=op[s,t];e2=op[u,v]
        if e1>=0 and e1==e2: good+=1
    print(f"p={p} a={a} b={b} |E|={N} m=|x+H|={m} loads={loads} good quadruples={good} of m^4={m**4}")
    break
  break
