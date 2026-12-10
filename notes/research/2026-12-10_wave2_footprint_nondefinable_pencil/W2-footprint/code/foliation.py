# Verify the 'excess foliation' reformulation: R = A F1 + B F2 + C F3 (deg A,B,C = d), V=(B,C,A).
import sys, flint, itertools
from excess import allpts, norm, dot
def run(p,Bset):
    Bset=[norm(b,p) for b in Bset]; s=len(Bset); d=s-p-1
    ctx=flint.nmod_mpoly_ctx.get(('X','Y','Z'),modulus=p); X,Y,Z=ctx.gens()
    R=ctx.from_dict({(0,0,0):1})
    for b in Bset: R=R*(b[0]*X+b[1]*Y+b[2]*Z)
    F=[X**p*Y-X*Y**p, Y**p*Z-Y*Z**p, Z**p*X-Z*X**p]
    mons=[(i,j,d-i-j) for i in range(d+1) for j in range(d+1-i)]
    cols=[]
    for k in range(3):
        for m in mons:
            cols.append((F[k]*ctx.from_dict({m:1})).to_dict())
    allm=sorted(set(e for c in cols for e in c)|set(R.to_dict()))
    idx={e:i for i,e in enumerate(allm)}
    nr=len(allm); nc=len(cols)
    M=flint.nmod_mat(nr,nc+1,p)
    for j,c in enumerate(cols):
        for e,v in c.items(): M[idx[e],j]=v
    for e,v in R.to_dict().items(): M[idx[e],nc]=v
    rref,rank=M.rref()
    # extract a solution: pivots
    sol=[0]*nc; piv=[]
    r=0
    for i in range(rank):
        row=[int(rref[i,j]) for j in range(nc+1)]
        jj=next(j for j in range(nc+1) if row[j])
        assert jj<nc, "inconsistent"
        sol[jj]=row[nc]
    n=len(mons)
    A=ctx.from_dict({mons[i]:sol[i] for i in range(n) if sol[i]})
    Bp=ctx.from_dict({mons[i]:sol[n+i] for i in range(n) if sol[n+i]})
    Cp=ctx.from_dict({mons[i]:sol[2*n+i] for i in range(n) if sol[2*n+i]})
    assert A*F[0]+Bp*F[1]+Cp*F[2]==R
    V=(Bp,Cp,A)
    P=allpts(p)
    # (1) invariance of dual lines of B points: for b in B, line M_b = {l : b.l=0}; param l = a + t c
    def tL(a,c):
        # t_L(t) = det(V(a+tc), a, c) as univariate poly in t: evaluate at t=0..p? compute via substitution in Laurent: use sample points (degree d<p ok)
        vals=[]
        for t in range(p):
            l=[(a[i]+t*c[i])%p for i in range(3)]
            v=[int(Vi(*l)) for Vi in V]
            det=(v[0]*(a[1]*c[2]-a[2]*c[1])-v[1]*(a[0]*c[2]-a[2]*c[0])+v[2]*(a[0]*c[1]-a[1]*c[0]))%p
            vals.append(det)
        return vals
    def basis_of_line(b):
        pts=[l for l in P if dot(l,b,p)==0]; return pts[0],pts[1],pts
    inv_ok=True
    for b in Bset:
        a,c,_=basis_of_line(b)
        if any(tL(a,c)): inv_ok=False
    # (2) order of T_l0 at l0 equals x_l0: test by restricting to random lines through l0 (order along generic line = multiplicity)
    xl={l:sum(1 for b in Bset if dot(b,l,p)==0) for l in P}
    xl.update({norm(l,p):v for l,v in list(xl.items())})
    # compute order of T restricted to line l0 + t*w using polynomial in t over GF(p): build univariate poly by multiplying (exact, via flint univariate)
    R1=flint.nmod_poly
    ctx2=flint.nmod_mpoly_ctx.get(('t',),modulus=p); (tt,)=ctx2.gens()
    import random; rnd=random.Random(0); ord_ok=True; hist={}
    for l0 in P:
        o_min=None
        for trial in range(4):
            w=[rnd.randrange(p) for _ in range(3)]
            sub=[l0[i]+w[i]*tt for i in range(3)]
            Vt=[Vi.compose(*sub,ctx=ctx2) for Vi in V]
            # T = det(V(P), l0, P) with P = l0 + t w -> det(V, l0, l0+tw) = t det(V,l0,w)
            cr=[(l0[1]*w[2]-l0[2]*w[1])%p,(l0[2]*w[0]-l0[0]*w[2])%p,(l0[0]*w[1]-l0[1]*w[0])%p]
            T=(Vt[0]*cr[0]+Vt[1]*cr[1]+Vt[2]*cr[2])*tt
            if T==0: continue
            o=min(e[0] for e in T.to_dict())
            o_min=o if o_min is None else min(o_min,o)
        x=xl[l0]; hist[(x,o_min)]=hist.get((x,o_min),0)+1
        if o_min!=x: ord_ok=False
    print("   (load x, order of T at l0) histogram:",sorted(hist.items()), " all equal:",ord_ok)
    print(f"p={p} s={s} d={d}: dual lines of B invariant: {inv_ok}")
    # (3) for A not in B, t_L zeros = rational lines through A with multiplicity x-1: check sum and values
    split_ok=True
    for Apt in P:
        if norm(Apt,p) in Bset: continue
        a,c,pts=basis_of_line(Apt)
        vals=tL(a,c)
        # zeros among t in F_p correspond to points a+tc ; the point c (t=inf) separately
        for t in range(p):
            l=norm([(a[i]+t*c[i])%p for i in range(3)],p)
            if (vals[t]==0) != (xl[l]>=2): split_ok=False
    print(f"   for A not in B: tangency zeros on dual line = lines through A with x>=2: {split_ok}")
    return V
if __name__=="__main__":
    p=int(sys.argv[1]); B=[tuple(int(t) for t in l.split()) for l in open(sys.argv[2]) if l.strip() and not l.startswith('#')]
    run(p,B)
