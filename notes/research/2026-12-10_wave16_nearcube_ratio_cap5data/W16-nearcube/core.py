import itertools, json, flint
def points(p):
    P=[]
    for x in range(p):
        for y in range(p): P.append((x,y,1))
    for x in range(p): P.append((x,1,0))
    P.append((1,0,0)); return P
def inc(p):
    P=points(p)
    L=[[i for i,v in enumerate(P) if (u[0]*v[0]+u[1]*v[1]+u[2]*v[2])%p==0] for u in P]
    return P,L
def loads(p,S):
    P,L=inc(p); Ss=set(S)
    return [len(Ss.intersection(l)) for l in L]
def inv3(A,p):
    # inverse of 3x3 mod p
    import sympy
    Mx=sympy.Matrix(A)
    return [[int(x)%p for x in row] for row in Mx.inv_mod(p).tolist()]
def mul(A,v,p): return tuple(sum(A[i][k]*v[k] for k in range(3))%p for i in range(3))
def affine_coords(p,S,u,Q):
    """line u (coeff vector) as line at infinity, point Q on it -> vertical direction (0,1,0).
    returns list of affine (a,b) for S points off u, and the points of S on u (new coords)"""
    P=points(p)
    on=[v for v in P if sum(u[i]*v[i] for i in range(3))%p==0]
    assert Q in on
    e1=[v for v in on if v!=Q][0]
    e3=[v for v in P if sum(u[i]*v[i] for i in range(3))%p!=0][0]
    B=[[e1[i],Q[i],e3[i]] for i in range(3)]
    Bi=inv3(B,p)
    aff=[];inf=[]
    for i in S:
        w=mul(Bi,P[i],p)
        if w[2]==0: inf.append(w)
        else:
            zi=pow(w[2],p-2,p); aff.append((w[0]*zi%p,w[1]*zi%p))
    return aff,inf
def redei(p,aff):
    ctx=flint.nmod_mpoly_ctx.get(('T','M'),modulus=p)
    T,M=ctx.gens()
    R=ctx.from_dict({(0,0):1})
    for (a,b) in aff: R*= (T+a*M-b)
    return ctx,R
def split(p,ctx,R):
    """R = (T^p-T) G + (M^p-M) H + rem; T-reduction first"""
    from collections import defaultdict
    r=defaultdict(int); 
    for k,c in R.to_dict().items(): r[k]=int(c)%p
    G=defaultdict(int);H=defaultdict(int)
    while True:
        ks=[k for k,c in r.items() if c and (k[0]>=p or k[1]>=p)]
        if not ks: break
        k=max(ks)
        c=r.pop(k)
        i,j=k
        if i>=p:
            G[(i-p,j)]=(G[(i-p,j)]+c)%p; r[(i-p+1,j)]=(r[(i-p+1,j)]+c)%p
        else:
            H[(i,j-p)]=(H[(i,j-p)]+c)%p; r[(i,j-p+1)]=(r[(i,j-p+1)]+c)%p
    rem={k:c for k,c in r.items() if c}
    mk=lambda D: ctx.from_dict({k:c for k,c in D.items() if c%p})
    return mk(G),mk(H),rem
