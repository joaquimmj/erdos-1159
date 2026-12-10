# Affine plane AG(2,q) over GF(q), q prime or small prime power. Points indexed x*q+y.
import itertools
def gf(q):
    # returns add, mul tables for GF(q)
    import sympy
    f=sympy.factorint(q); assert len(f)==1; p,e=list(f.items())[0]
    if e==1:
        add=[[ (a+b)%p for b in range(q)] for a in range(q)]
        mul=[[ (a*b)%p for b in range(q)] for a in range(q)]
        return add,mul
    # find irreducible monic poly of degree e over GF(p)
    from sympy import Poly, symbols, GF as sGF
    X=symbols('X')
    for coeffs in itertools.product(range(p),repeat=e):
        P=Poly([1]+list(coeffs),X,modulus=p)
        if P.is_irreducible: break
    c=[int(x)%p for x in P.all_coeffs()]  # leading 1
    def tovec(a): return [(a//p**i)%p for i in range(e)]
    def toint(v): return sum(v[i]*p**i for i in range(e))
    def pmul(u,v):
        r=[0]*(2*e-1)
        for i in range(e):
            for j in range(e): r[i+j]=(r[i+j]+u[i]*v[j])%p
        # reduce by X^e = -(c1 X^{e-1}+...+ce)
        for k in range(2*e-2,e-1,-1):
            t=r[k]; r[k]=0
            for i in range(1,e+1):
                r[k-i]=(r[k-i]-t*c[i])%p
        return r[:e]
    add=[[toint([(x+y)%p for x,y in zip(tovec(a),tovec(b))]) for b in range(q)] for a in range(q)]
    mul=[[toint(pmul(tovec(a),tovec(b))) for b in range(q)] for a in range(q)]
    return add,mul
def ag_lines(q):
    add,mul=gf(q)
    L=[]
    for m in range(q):          # y = m x + t
        for t in range(q):
            L.append(sorted(x*q+add[mul[m][x]][t] for x in range(q)))
    for c in range(q):          # x = c
        L.append(sorted(c*q+y for y in range(q)))
    return L
def check(q,S,L=None):
    L=L or ag_lines(q); S=set(S)
    loads=[len(S&set(l)) for l in L]
    return min(loads),max(loads),loads
