import numpy as np, sys, random
def prim_root(p):
    fac=[]; n=p-1; d=2; m=n
    while d*d<=m:
        if m%d==0:
            fac.append(d)
            while m%d==0: m//=d
        d+=1
    if m>1: fac.append(m)
    for g in range(2,p):
        if all(pow(g,n//f,p)!=1 for f in fac): return g
def loads(p,pts):
    # generic lines y = a x + b, a,b != 0 ; pts list of (x,y) affine torus points
    L=np.zeros((p,p),dtype=np.int32)
    A=np.arange(p)
    for (x,y) in pts:
        b=(y-A*x)%p
        L[A,b]+=1
    return L[1:,1:].ravel()
def fm(Lv,j):
    r=np.ones_like(Lv,dtype=np.float64)
    for i in range(j): r*=(Lv-i)
    return r.mean()
def run(p,s,t,e,K,seed,mode):
    rng=random.Random(seed); g=prim_root(p); n=p-1
    lg={pow(g,k,p):k for k in range(n)}
    # curves y^s = c x^t; base point: (x_c,y_c) with a param; points (x_c a^s, y_c a^t)
    # torus points grouped: point (x,y) on curve c = y^s/x^t ; choose class via orbit under H^{(e)}
    # H^{(e)}-orbit id: (c, class) ; define class: for curve c pick base point b_c = first point found; class = log(a) mod e where point = b_c * a
    # Use: orbit of (x,y) under a in D_e. Enumerate all orbits by picking random torus points.
    pts=set(); chosen=0; orbits=[]
    tried=set()
    while chosen<K:
        x=rng.randrange(1,p); y=rng.randrange(1,p)
        c=(pow(y,s,p)*pow(pow(x,t,p),p-2,p))%p
        if mode=='samecurveclass':
            pass
        orb=frozenset(((x*pow(a,s,p))%p,(y*pow(a,t,p))%p) for a in (pow(g,e*k,p) for k in range(n//e)))
        if orb & pts: continue
        pts|=orb; chosen+=1
    Lv=loads(p,list(pts))
    mu=fm(Lv,1)
    return [fm(Lv,j)/mu**j-1 for j in range(2,t+2)], mu, (Lv==0).mean(), np.exp(-mu)
p=int(sys.argv[1])
for (s,t) in [(1,4),(2,5),(1,3)]:
    for e in [1,3,6,12]:
        if (p-1)%e: continue
        for seed in range(2):
            r,mu,p0,pe=run(p,s,t,e,3*e,seed,'rand')
            print(p,s,t,e,seed,'mu=%.3f'%mu,' '.join('%+.3f'%x for x in r),'P0=%.3f e^-mu=%.3f'%(p0,pe),flush=True)
