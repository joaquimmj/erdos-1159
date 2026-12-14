import sys; sys.path.insert(0,''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'')
from indep import *
def span(F,gens):
    G={(0,0)}
    for g in gens:
        new=set()
        for h in G:
            x=h
            for t in range(F.p):
                new.add(x); x=(F.add[x[0],g[0]],F.add[x[1],g[1]])
        G=new
    return G
def rad(F,G):
    return [u for u in G if all(symp(F,u,v)==0 for v in G)]
for (p,r) in [(3,3),(5,1),(3,2)]:
    F=Field(p,r); q=F.q; O=ops(F); pts=list(O)
    for trial in range(6):
        k=rng.integers(1,2*r+1)
        gens=[pts[i] for i in rng.integers(len(pts),size=k)]
        G=span(F,gens); R=rad(F,G)
        val,ev=tn(rhoS(F,O,G))
        print(f"q={q} |G|={len(G)} |rad|={len(R)} tn={val:.4f} formula={q/np.sqrt(len(G)*len(R)):.4f} rank={np.sum(abs(ev)>1e-9)} vs {q//len(R)}")
# Corollary S_3 and Theorem T
for r in [2,3,4]:
    F=Field(3,r); q=F.q
    w=np.exp(2j*np.pi/3)
    Gam=[(x,F.pw(x,3)) for x in range(q)]
    Gm=[(x,F.neg[F.pw(x,3)]) for x in range(q)]
    def rho_of(S):
        R=np.zeros((q,q),complex)
        for (a,b) in S: R+=Aop(F,a,b)
        return R/len(S)
    t1,_=tn(rho_of(Gam))
    S=list(set(Gam)|set(Gm))
    t2,ev=tn(rho_of(S))
    # projective loads with ideal point at vertical direction
    Sset=set(S); loads=[]
    for m in range(q):
        for c in range(q):
            loads.append(sum((x,F.add[F.mul[m,x],c]) in Sset for x in range(q)))  # slope-m lines (ideal pt (1:m:0) not in S)
    for c in range(q): loads.append(sum((c,y) in Sset for y in range(q))+1)
    loads.append(1)
    d=(r-1)//2
    print(f"r={r} q={q}: tn(Gamma)={t1:.4f} pred={np.sqrt(q/(3 if r%2 else 9)):.4f}; two-graph s={len(S)} tn={t2:.4f} bound={q/(2*q*3**(-d)+1):.3f} loads {min(loads)}..{max(loads)} minEig {ev.min():.3f}")
# Baer and unital at q=9; parallel lines PSD
F=Field(3,2); q=9; O=ops(F)
sub=[i for i in range(9) if F.pw(i,3)==i]
print("F3 inside F9:",sub)
B=[(a,b) for a in sub for b in sub]
print("Baer tn",tn(rhoS(F,O,B))[0])
U=[(a,b) for a in range(9) for b in range(9) if F.add[F.add[F.pw(a,4),F.pw(b,4)],1]==0]
print("unital affine pts",len(U),"tn",tn(rhoS(F,O,U))[0])
L=[(x,F.add[F.mul[2,x],c]) for x in range(9) for c in [0,1,5]]
print("3 parallel lines: min eig",tn(rhoS(F,O,L))[1].min())
