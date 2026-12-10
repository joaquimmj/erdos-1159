# numeric check of the exact identity for G=3e_orb-(K+D)^2 with non-uniform weights, on actual
# incidence structures (dual arrangements of point sets in PG(2,p)); purely combinatorial check.
import json, random, itertools, numpy as np
from tool import plane
def arrangement(p,S):
    P,I,L=plane(p); Sset=set(S); pts=[]
    for l in range(len(P)):
        on=[S.index(x) for x in L[l] if x in Sset]
        if len(on)>=2: pts.append(on)
    return pts
def direct(n,pts,a,b,blow):
    # blow: set of point indices blown up (must include all k>=3)
    eY=3+len(blow); A=sum(a)
    eorb=eY - sum(2*ai for ai in a) - sum(2*b[q] for q in blow)
    for q,on in enumerate(pts):
        if q in blow: eorb+=sum(b[q]*a[i] for i in on)
        else:
            assert len(on)==2; eorb+=a[on[0]]*a[on[1]]
    KD2=(A-3)**2-sum((1+b[q]-sum(a[i] for i in pts[q]))**2 for q in blow)
    return 3*eorb-KD2
def formula(n,pts,a,b,blow):
    G=-sum(ai*ai for ai in a)
    for q,on in enumerate(pts):
        if q in blow:
            k=len(on); Ap=sum(a[i] for i in on)
            G+=0.25*sum((a[i]-a[j])**2 for i,j in itertools.combinations(on,2))+(4-k)/4*sum(a[i]**2 for i in on)+(b[q]+Ap/2-2)**2
        else: G+=a[on[0]]*a[on[1]]
    return G
base='scratch/atk/'
S=json.load(open(base+'W2-pclosed-test/A11_cap4_p11.json'))[0]
for p,S in [(11,S),(7,json.load(open(base+'A03/cap4_p7.json'))[5])]:
    pts=arrangement(p,S); n=len(S); rnd=random.Random(1)
    for trial in range(5):
        a=[rnd.random() for _ in range(n)]; b=[rnd.random() for _ in pts]
        blow={q for q,on in enumerate(pts) if len(on)>=3 or rnd.random()<0.3}
        d=direct(n,pts,a,b,blow); f=formula(n,pts,a,b,blow)
        print(p,n,round(d,9),round(f,9))
