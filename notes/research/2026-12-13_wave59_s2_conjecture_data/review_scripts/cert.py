import sympy as sp, itertools, sys
x,mu=sp.symbols('x mu')
def ffexp(poly,j):
    # express poly in x (deg<=j) as sum c_i (x)_i, return sum c_i mu^i
    P=sp.Poly(sp.expand(poly),x); res=0
    rem=P
    for i in range(j,-1,-1):
        ffi=sp.Poly(sp.ff(x,i),x) if i>0 else sp.Poly(1,x)
        c=rem.coeff_monomial(x**i) if i>0 else rem.coeff_monomial(1)
        res+=c*mu**i; rem=rem-c*ffi
    assert rem.is_zero
    return sp.expand(res)
def check(C,j):
    pts=list(range(1,C+1)); facets=[]
    for R in itertools.combinations(pts,j):
        Rs=set(R); ok=True
        for a,b in itertools.combinations([p for p in pts if p not in Rs],2):
            if sum(1 for r in R if a<r<b)%2: ok=False;break
        if not ok: continue
        F=sp.prod([x-r for r in R]); sgn=None
        for p in pts:
            if p in Rs: continue
            v=F.subs(x,p); sgn=1 if v>0 else -1; break
        facets.append(sp.expand(sgn*ffexp(F,j)))
    # covered set: mu in [1,C] where some facet value <0. Get breakpoints: all real roots in [1,C]
    bps={sp.Integer(1),sp.Integer(C)}
    for f in facets:
        for r in sp.Poly(f,mu).real_roots():
            if 1<=r<=C: bps.add(r)
    bps=sorted(bps,key=lambda r: float(r))
    bad=[]; minmargin=1e9
    test=list(bps)+[ (bps[i]+bps[i+1])/2 for i in range(len(bps)-1)]
    for m in test:
        vals=[f.subs(mu,m) for f in facets]
        mn=min(sp.N(v,30) for v in vals)
        if mn>=0: bad.append(float(m))
        minmargin=min(minmargin,-float(mn))
    return len(facets),bad,minmargin
for C,j in [(11,6),(11,5),(7,4),(14,8),(8,6)]:
    print(C,j,check(C,j),flush=True)
