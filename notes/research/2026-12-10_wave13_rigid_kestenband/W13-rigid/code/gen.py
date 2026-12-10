# generate PG(2,q) incidence for prime q (and q=4,8,9 via small GF) ; output: N, lines as point lists
import sys, itertools
q=int(sys.argv[1])
# GF(q) arithmetic
def gf(q):
    import sympy
    p=sympy.factorint(q); (pp,e),=p.items()
    if e==1:
        add=lambda a,b:(a+b)%q; mul=lambda a,b:(a*b)%q
        return list(range(q)),add,mul
    # find irreducible poly of degree e over F_pp
    from itertools import product
    def polymulmod(a,b,mod):
        res=[0]*(2*e)
        for i,x in enumerate(a):
            for j,y in enumerate(b): res[i+j]=(res[i+j]+x*y)%pp
        for d in range(2*e-1,e-1,-1):
            c=res[d]
            if c:
                for k in range(e+1): res[d-e+k]=(res[d-e+k]-c*mod[k])%pp
        return res[:e]
    for coeffs in product(range(pp),repeat=e):
        mod=list(coeffs)+[1]
        # irreducible check: no roots for e<=3; for e=... brute force: check field by order of elements
        elems=[list(t) for t in product(range(pp),repeat=e)]
        ok=True
        nz=[x for x in elems if any(x)]
        for a in nz:
            for b in nz:
                if not any(polymulmod(a,b,mod)): ok=False;break
            if not ok: break
        if ok: break
    enc=lambda v: sum(c*pp**i for i,c in enumerate(v))
    dec=lambda n:[(n//pp**i)%pp for i in range(e)]
    add=lambda a,b: enc([(x+y)%pp for x,y in zip(dec(a),dec(b))])
    mul=lambda a,b: enc(polymulmod(dec(a),dec(b),mod))
    return list(range(q)),add,mul
F,add,mul=gf(q)
pts=[]
for a in F:
    for b in F: pts.append((1,a,b))
for b in F: pts.append((0,1,b))
pts.append((0,0,1))
idx={p:i for i,p in enumerate(pts)}
lines=[]
for L in pts:
    ln=[i for i,p in enumerate(pts) if add(add(mul(L[0],p[0]),mul(L[1],p[1])),mul(L[2],p[2]))==0]
    lines.append(ln)
N=len(pts)
print(q,N)
for ln in lines: print(' '.join(map(str,ln)))
