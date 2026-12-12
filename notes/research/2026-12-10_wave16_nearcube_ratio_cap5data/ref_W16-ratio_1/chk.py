import sympy as sp, itertools
from collections import Counter
p=7; w=2
T,m=sp.symbols('T m')
def nrm(v):
    v=[c%p for c in v]
    for i in (2,1,0):
        if v[i]: iv=pow(v[i],-1,p); return tuple(c*iv%p for c in v)
P2=sorted({nrm(v) for v in itertools.product(range(p),repeat=3) if any(v)})
S=[(1,0,0),(0,1,0),(0,0,1)]+[nrm((1,pow(w,a,p),pow(w,b,p))) for a in range(3) for b in range(3)]
S=sorted(set(S)); assert len(S)==12
dot=lambda L,P: sum(x*y for x,y in zip(L,P))%p
ld={L:sum(dot(L,P)==0 for P in S) for L in P2}
print(Counter(ld.values()))
print("minimal",all(any(ld[L]==1 and dot(L,P)==0 for L in P2) for P in S))
def run(Q0,L0):
    # find matrix M sending Q0->(0,1,0), L0 -> z=0 line
    R1=next(P for P in P2 if P!=Q0 and dot(L0,P)==0)
    R3=next(P for P in P2 if dot(L0,P))
    Minv=sp.Matrix([[R1[i],Q0[i],R3[i]] for i in range(3)])
    M=Minv.inv_mod(p)
    aff=[]
    for P in S:
        if P==Q0: continue
        x=[int(sum(M[i,j]*P[j] for j in range(3)))%p for i in range(3)]
        assert x[2]
        iz=pow(x[2],-1,p); aff.append((x[0]*iz%p,x[1]*iz%p))
    H=sp.Poly(sp.prod([T+a*m-b for a,b in aff]),T,m,modulus=p)
    R=dict(H.as_dict()); Gd={}; Kd={}
    ch=True
    while ch:
        ch=False
        for (i,j),c in list(R.items()):
            c%=p
            if c==0: del R[(i,j)]; continue
            if i>=p:
                del R[(i,j)]; Gd[(i-p,j)]=(Gd.get((i-p,j),0)+c)%p; R[(i-p+1,j)]=(R.get((i-p+1,j),0)+c)%p; ch=True
            elif j>=p:
                del R[(i,j)]; Kd[(i,j-p)]=(Kd.get((i,j-p),0)+c)%p; R[(i,j-p+1)]=(R.get((i,j-p+1),0)+c)%p; ch=True
    R={k:v%p for k,v in R.items() if v%p}
    assert not R, R
    G=sp.Poly.from_dict(Gd or {(0,0):0},T,m,modulus=p); K=sp.Poly.from_dict(Kd or {(0,0):0},T,m,modulus=p)
    assert (G*sp.Poly(T**p-T,T,m,modulus=p)+K*sp.Poly(m**p-m,T,m,modulus=p)-H).is_zero
    d=max(G.total_degree(),K.total_degree())
    vT=-K; vm=G
    res=Counter()
    for t0 in range(p):
        for m0 in range(p):
            if G.eval({T:t0,m:m0})%p==0 and K.eval({T:t0,m:m0})%p==0:
                k=sum((t0+a*m0-b)%p==0 for a,b in aff)
                J=sp.Matrix([[vT.diff(T).eval({T:t0,m:m0}),vT.diff(m).eval({T:t0,m:m0})],[vm.diff(T).eval({T:t0,m:m0}),vm.diff(m).eval({T:t0,m:m0})]])
                J=J.applyfunc(lambda z:int(z)%p)
                # eigenvalues in F_p by brute force
                ev=[l for l in range(p) if (J-l*sp.eye(2)).det()%p==0]
                cp=sp.Poly(sp.Symbol('x')**2-J.trace()*sp.Symbol('x')+J.det(),modulus=p)
                if len(ev)==2: rat=tuple(sorted({ev[0]*pow(ev[1],-1,p)%p, ev[1]*pow(ev[0],-1,p)%p}))
                elif len(ev)==1:
                    rat=('rep',ev[0], 'scalar' if all((J-ev[0]*sp.eye(2))[i]%p==0 for i in range(4)) else 'jordan')
                else: rat=('nonsplit',)
                res[(k,rat)]+=1
    # v^p
    a,b=sp.Poly(T,T,m,modulus=p),sp.Poly(m,T,m,modulus=p)
    def V(f): return vT*f.diff(T)+vm*f.diff(m)
    for _ in range(p): a=V(a); b=V(b)
    wedge=a*vm-b*vT
    q,rr=sp.div(a,vT)
    q2,rr2=sp.div(b,vm)
    return d,res,wedge.is_zero,rr.is_zero,q.total_degree(),q==q2
seen=0
for Q0 in S:
  for L0 in P2:
    if ld[L0]==1 and dot(L0,Q0)==0:
      print(Q0,L0,run(Q0,L0)); seen+=1
      if seen>=3: break
  if seen>=3: break
