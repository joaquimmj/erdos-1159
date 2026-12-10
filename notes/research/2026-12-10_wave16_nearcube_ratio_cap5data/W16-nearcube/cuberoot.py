# Theorem A check: weighted Redei-type G; U = polypart of G^{1/3}; check wdeg(U)<=d/3, deg_T(G-U^3)<=2d/3-1,
# and G = U^3 when > d cube specialisations.
import random, flint
def rand_redei(p,d):
    # coefficient g_k(M) of T^{d-k}, deg<=k; g_0=1
    return [flint.nmod_poly([1],p)]+[flint.nmod_poly([random.randrange(p) for _ in range(k+1)],p) for k in range(1,d+1)]
def mulT(a,b,p):  # polys in T given as lists coeffs-in-M of T^{n-k} (descending)
    n=len(a)+len(b)-1; c=[flint.nmod_poly([0],p) for _ in range(n)]
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c
def cuberoot_poly(g,p):
    d=len(g)-1; u=d//3; inv3=pow(3,p-2,p)
    h=[flint.nmod_poly([1],p)]
    for k in range(1,u+1):
        h3=mulT(mulT(h,h,p),h,p)
        cur=h3[k] if k<len(h3) else flint.nmod_poly([0],p)
        h.append((g[k]-cur)*inv3)
    return h
def check(p,d,trials=20):
    ok=True
    for _ in range(trials):
        g=rand_redei(p,d); h=cuberoot_poly(g,p)
        wd=max(h[k].degree()-k for k in range(len(h)) if h[k]!=0)
        U3=mulT(mulT(h,h,p),h,p)
        R=[g[k]-U3[k] for k in range(d+1)]
        first=min([k for k in range(d+1) if R[k]!=0],default=None)
        ok &= (wd<=0) and (first is None or first> d//3)
    return ok
for p,d in [(7,6),(11,9),(13,12),(31,27),(101,99)]:
    print(p,d,check(p,d,5))
# extraction: G=U^3 at > d values => global
p,d=31,27
u=[flint.nmod_poly([1],p)]+[flint.nmod_poly([random.randrange(p) for _ in range(k+1)],p) for k in range(1,d//3+1)]
G=mulT(mulT(u,u,p),u,p)
h=cuberoot_poly(G,p); print('recover U exactly:', all(h[k]==u[k] for k in range(len(u))))
