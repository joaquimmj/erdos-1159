# General identity: G = 3 e_orb(Y,D) - (K_Y+D)^2 for smooth curves X_a (deg d_a, weight w_a) in P^2,
# ordinary (transversal) singularities, Y = blow up of a set B of singular points, E_p weight b_p.
# Direct computation (intersection theory on Y + SNC orbifold Euler number) vs closed form.
import random, itertools
from fractions import Fraction as Fr
def direct(deg, w, pts, B, b):
    # pts: list of sets of component indices (each point = transversal intersection of these comps)
    N=len(deg); nB=len(B)
    KY2=9-nB; eY=3+nB
    g=[(d-1)*(d-2)//2 for d in deg]
    mB=[sum(1 for p in B if a in pts[p]) for a in range(N)]
    X2=[deg[a]**2-mB[a] for a in range(N)]
    KX=[2*g[a]-2-X2[a] for a in range(N)]
    def XX(a,c): return deg[a]*deg[c]-sum(1 for p in B if a in pts[p] and c in pts[p])
    KD2=KY2+2*sum(w[a]*KX[a] for a in range(N))+2*sum(b[p]*(-1) for p in B)
    KD2+=sum(w[a]*w[c]*(X2[a] if a==c else XX(a,c)) for a in range(N) for c in range(N))
    KD2+=2*sum(b[p]*w[a] for p in B for a in pts[p]) - sum(b[p]**2 for p in B)
    # SNC orbifold euler: e(Y\D)+sum (1-w) e(C°) + sum nodes (1-x)(1-y)
    unbl=[p for p in range(len(pts)) if p not in B]
    for p in unbl: assert len(pts[p])==2
    nodes_on=[sum(1 for p in unbl if a in pts[p])+mB[a] for a in range(N)]
    eC=[2-2*g[a]-nodes_on[a] for a in range(N)]
    eE={p:2-len(pts[p]) for p in B}
    nodes=[(w[min(pts[p])],w[max(pts[p])]) for p in unbl]+[(w[a],b[p]) for p in B for a in pts[p]]
    eD=sum(2-2*g[a] for a in range(N))+sum(2 for p in B)-len(nodes)  # e(D) = sum e(comp) - #nodes
    eYD=eY-eD
    eorb=eYD+sum((1-w[a])*eC[a] for a in range(N))+sum((1-b[p])*eE[p] for p in B)+sum((1-x)*(1-y) for x,y in nodes)
    return 3*eorb-KD2
def closed(deg,w,pts,B,b):
    N=len(deg)
    G=3*sum(w[a]*deg[a]*(deg[a]-1) for a in range(N))-sum(w[a]*deg[a] for a in range(N))**2
    for p in range(len(pts)):
        W=sum(w[a] for a in pts[p])
        if p in B: G+=Fr(3,4)*W**2+(b[p]+W/2-2)**2
        else:
            x,y=[w[a] for a in pts[p]]; G+=3*x*y
    return G
random.seed(1)
for trial in range(300):
    N=random.randint(2,6); deg=[random.randint(1,3) for _ in range(N)]
    # build points consistent with Bezout: for each pair need deg_a*deg_c incidences
    need={(a,c):deg[a]*deg[c] for a in range(N) for c in range(a+1,N)}
    pts=[]
    # create some multi points greedily
    for _ in range(random.randint(0,4)):
        k=random.randint(3,min(N,5)) if N>=3 else 2
        S=random.sample(range(N),k)
        if all(need[(min(x,y),max(x,y))]>0 for x,y in itertools.combinations(S,2)):
            for x,y in itertools.combinations(S,2): need[(min(x,y),max(x,y))]-=1
            pts.append(set(S))
    for (a,c),m in need.items():
        for _ in range(m): pts.append({a,c})
    B=[p for p in range(len(pts)) if len(pts[p])>=3 or random.random()<0.3]
    w=[Fr(random.randint(0,12),12) for _ in range(N)]; b={p:Fr(random.randint(-6,12),12) for p in B}
    assert direct(deg,w,pts,B,b)==closed(deg,w,pts,B,b),(deg,pts)
print("identity verified on 300 random configurations (exact rationals)")
