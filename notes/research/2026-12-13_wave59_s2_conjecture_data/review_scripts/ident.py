import numpy as np, itertools, sys
def points(p):
    P=[]
    for x in range(p):
        for y in range(p): P.append((x,y,1))
    for y in range(p): P.append((1,y,0))
    P.append((0,1,0)); return P
def load(p,S):
    h=np.zeros((p,p))
    for (x,y,z) in S:
        if z==1:
            for m in range(p): h[m,(y-m*x)%p]+=1
        elif x==1:  # (1:Y:0) on lines slope Y
            h[y,:]+=1
    return h
def stats(p,h):
    f=h-h.mean(); v=(f**2).mean(); G=p*p
    # direct T
    T=0.0
    for a in range(p):
      for b in range(p):
        fa=np.roll(f,(-a,-b),(0,1))
        for c in range(p):
          for d in range(p):
            fc=np.roll(f,(-c,-d),(0,1)); fac=np.roll(f,(-(a+c),-(b+d)),(0,1))
            T+=(f*fa*fc*fac).sum()**2
    N3=T/(G**3*v**4)
    A=np.array([[(f*np.roll(f,(-a,-b),(0,1))).sum() for b in range(p)] for a in range(p)])
    tau=A/A[0,0]
    fr=f[(-np.arange(p))%p][:,(-np.arange(p))%p]  # f(-z)
    B=np.array([[(f*np.roll(fr,(a,b),(0,1))).sum() for b in range(p)] for a in range(p)])  # sum f(z) f(t-z)
    c=B/A[0,0]
    PhiE=(tau**4).sum(); PhiH=(c**4).sum(); N2=(tau**2).sum()
    F=np.fft.fft2(f)
    Q8=(np.abs(F)**8).sum()/(G**7*v**4)
    Om=6*N2**2/G-4*Q8
    Rid=N3-3*PhiE-PhiH+Om
    # K x K enumeration
    eps=list(itertools.product([0,1],repeat=3))
    basis=[[(-1)**(e[0]+e[1]) for e in eps],[(-1)**(e[0]+e[2]) for e in eps],[(-1)**(e[1]+e[2]) for e in eps],[(-1)**(e[0]+e[1]+e[2]) for e in eps]]
    Bm=np.array(basis)%p  # 4x8
    coeffs=np.array(list(itertools.product(range(p),repeat=4)))  # p^4 x 4
    K=((coeffs@Bm)%p).astype(np.int8)
    n=len(K)
    U=np.repeat(K,n,axis=0); V=np.tile(K,(n,1))
    prod=np.ones(len(U),dtype=complex)
    for j in range(8): prod*=F[U[:,j],V[:,j]]
    Tk=prod.sum().real/G**4
    idx={e:i for i,e in enumerate(eps)}
    def inloc(perm,sgn):
        ok=np.ones(len(U),bool)
        for e in eps:
            i=idx[e]; k=idx[perm(e)]
            ok&=(U[:,k]==((sgn*U[:,i].astype(np.int16))%p))&(V[:,k]==((sgn*V[:,i].astype(np.int16))%p))
        return ok
    L=[inloc(lambda e,i=i:tuple(e[j]^(1 if j==i else 0) for j in range(3)),-1) for i in range(3)]
    La=inloc(lambda e:tuple(1-x for x in e),1)
    anyl=L[0]|L[1]|L[2]|La
    norm=G**4*G**3*v**4
    Rgen=prod[~anyl].sum().real/norm
    locs=[prod[l].sum().real/norm for l in L+[La]]
    return dict(N3=N3,N3K=Tk/(G**3*v**4),PhiE=PhiE,PhiH=PhiH,Om=Om,R_identity=Rid,R_direct=Rgen,locsums=locs,sizes=[int(l.sum()) for l in L+[La]])
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[2]))
    p=int(sys.argv[1]); P=points(p)
    for trial in range(int(sys.argv[3])):
        k=rng.integers(p,3*p)
        S=[P[i] for i in rng.choice(len(P),k,replace=False)]
        if trial==0: S=[pt for pt in P if pt[2]==1 and (pt[1]-pt[0]**2)%p==0]+[(0,1,0)]  # conic incl V_inf? y=x^2 graph
        r=stats(p,load(p,S)); print(p,len(S),{k:(np.round(v,12) if not isinstance(v,list) else np.round(v,10).tolist()) for k,v in r.items()},flush=True)
