# Excess polynomial G of a blocking set B in PG(2,p): choose tangent line l_inf with point Pinf,
# map to l_inf: z=0, Pinf=(0,1,0). U = affine points (a,b). R(X,Y)=prod (X + a Y - b).
# G(X,Y) = sum_{i<=d} r_i(Y) X^{d-i}. Verify fibre identity and factor G over GF(p).
import sys, json, itertools
import flint
def inv(a,p): return pow(a%p,p-2,p)
def norm(v,p):
    v=[t%p for t in v]
    for t in v:
        if t: i=inv(t,p); return tuple((s*i)%p for s in v)
def allpts(p):
    P=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    return P
def dot(a,b,p): return sum(x*y for x,y in zip(a,b))%p
def solve3(M,p):  # inverse of 3x3 matrix mod p
    import copy
    A=[list(r)+[1 if i==j else 0 for j in range(3)] for i,r in enumerate(M)]
    for c in range(3):
        r=next(r for r in range(c,3) if A[r][c]%p)
        A[c],A[r]=A[r],A[c]; iv=inv(A[c][c],p); A[c]=[x*iv%p for x in A[c]]
        for r in range(3):
            if r!=c and A[r][c]: f=A[r][c]; A[r]=[(x-f*y)%p for x,y in zip(A[r],A[c])]
    return [row[3:] for row in A]
def analyse(p,B,tangent_choice=0,verbose=True):
    P=allpts(p); Bs=set(norm(b,p) for b in B); s=len(Bs)
    lines=P
    loads={l:sum(1 for b in Bs if dot(b,l,p)==0) for l in lines}
    assert min(loads.values())>=1, "not blocking"
    cap=max(loads.values())
    tang=[l for l in lines if loads[l]==1]
    linf=tang[tangent_choice]; Pinf=next(b for b in Bs if dot(b,linf,p)==0)
    # new coords: want linear map T on points with T(Pinf)=(0,1,0) and T(linf points) have z=0.
    # pick basis: e1 = some other point Q on linf, e2=Pinf, e3 = point not on linf.
    Q=next(q for q in P if dot(q,linf,p)==0 and norm(q,p)!=Pinf)
    O=next(o for o in P if dot(o,linf,p)!=0)
    M=[[Q[i],Pinf[i],O[i]] for i in range(3)]  # columns Q,Pinf,O ; new coords = M^{-1} old
    Mi=solve3(M,p)
    newB=[norm([sum(Mi[i][j]*b[j] for j in range(3)) for i in range(3)],p) for b in Bs]
    assert (0,1,0) in newB
    U=[(b[0]*inv(b[2],p)%p,b[1]*inv(b[2],p)%p) for b in newB if b[2]!=0]
    assert len(U)==s-1
    d=s-1-p
    ctx=flint.nmod_mpoly_ctx.get(('X','Y'),modulus=p); X,Y=ctx.gens()
    R=ctx.from_dict({(0,0):1})
    for a,b in U: R=R*(X+a*Y-b)
    # coefficients
    D=R.to_dict()
    G=ctx.from_dict({(e[0]-p,e[1]):c for e,c in D.items() if e[0]>=p})
    # check lacunarity: no monomials with X-degree in [d+2,p-1]
    bad=[e for e in D if d+2<=e[0]<=p-1]
    # fibre check
    ok=True
    for yv in range(p):
        mult={}
        for a,b in U: c=(b-a*yv)%p; mult[c]=mult.get(c,0)+1
        assert all(mult.get(c,0)>=1 for c in range(p))
        gy={}
        # compute prod (X-c)^{x-1} univariate
        poly=[1]
        for c in range(p):
            for _ in range(mult[c]-1):
                newp=[0]*(len(poly)+1)
                for i,co in enumerate(poly):
                    newp[i+1]=(newp[i+1]+co)%p; newp[i]=(newp[i]-c*co)%p
                poly=newp
        # evaluate G at Y=yv
        Gd=G.to_dict(); g=[0]*(d+1)
        for (ex,ey),co in Gd.items(): g[ex]=(g[ex]+co*pow(yv,ey,p))%p
        if g!=poly+[0]*(d+1-len(poly)) : ok=False
    fac=G.factor()
    if verbose:
        print(f"p={p} s={s} cap={cap} d={d} lacunary_gap_ok={not bad} fibre_identity={ok} totaldeg(G)={G.total_degree()}")
        print("  factors of G:", [(str(f) if f.total_degree()<=2 else f"<deg {f.total_degree()}>", e) for f,e in fac[1]])
    return G,fac,cap,d
if __name__=="__main__":
    p=int(sys.argv[1]); pts=json.load(open(sys.argv[2]))
    if isinstance(pts,dict): pts=pts["points"]
    allp=allpts(p)
    B=[allp[i] if isinstance(i,int) else tuple(i) for i in pts]
    for t in range(int(sys.argv[3]) if len(sys.argv)>3 else 1): analyse(p,B,t)
