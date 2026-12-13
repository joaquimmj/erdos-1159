import sys; sys.path.insert(0,''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'')
from indep import *
for (p,r) in [(3,2),(11,1),(5,1),(3,3),(7,1)]:
    F=Field(p,r); q=F.q; O=ops(F); w=np.exp(2j*np.pi/p)
    pts=list(O)
    e1=max(abs(np.trace(O[u]@O[v])-q*(u==v)) for u in pts[:15] for v in pts[:40])
    e1b=max(np.abs(O[u]@O[u]-np.eye(q)).max()+np.abs(O[u]-O[u].conj().T).max() for u in pts[:30])
    # lines projectors: y = m x + c in coords (a,b)=(x,y)
    eP=0
    for m in range(q):
        Ps=[sum(O[(x,F.add[F.mul[m,x],c])] for x in range(q))/q for c in range(q)]
        for P in Ps: eP=max(eP,np.abs(P@P-P).max(),abs(np.trace(P)-1))
        eP=max(eP,abs(np.trace(Ps[0]@Ps[1])))
    # I6
    bad=0;cnt=0
    for _ in range(60):
        u,v,w_=[pts[i] for i in rng.integers(len(pts),size=3)]
        z=(F.add[F.add[u[0],F.neg[v[0]]],w_[0]],F.add[F.add[u[1],F.neg[v[1]]],w_[1]])
        val=np.trace(O[u]@O[v]@O[w_]@O[z])
        uw=(F.add[u[0],F.neg[w_[0]]],F.add[u[1],F.neg[w_[1]]]); vw=(F.add[v[0],F.neg[w_[0]]],F.add[v[1],F.neg[w_[1]]])
        pred=q*w**(2*symp(F,uw,vw))
        bad=max(bad,abs(val-pred))
        z2=pts[rng.integers(len(pts))]
        if z2!=z: bad=max(bad,abs(np.trace(O[u]@O[v]@O[w_]@O[z2])))
    # I4/I5 random S
    S=[pts[i] for i in rng.choice(len(pts),size=2*q,replace=False)]
    R=rhoS(F,O,S); s=len(S)
    e4=abs(np.trace(R@R)-q/s)
    Sset=set(S); e5=0
    inv2=F.inv[F.add[1,1]]
    for x in range(q):
        for y in range(q):
            a=F.mul[F.add[x,y],inv2]; n=sum((a,b) in Sset for b in range(q))
            e5=max(e5,abs(R[x,y])-n/s)
    # Wigner
    eW=max(abs(np.trace(R@O[u]).real/q-(u in Sset)/s) for u in pts)
    print(f"q={q}: I1 {e1:.1e},{e1b:.1e} I3 {eP:.1e} I6 maxerr {bad:.1e} I4 {e4:.1e} I5 {e5:.1e}(<=0) I2 {eW:.1e}",flush=True)
