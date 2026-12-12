import sys, sympy as sp
from conicmodel import irr_cubic
q=int(sys.argv[1]); c0,c1,c2=irr_cubic(q)
a,b,c,u0,u1,u2=sp.symbols('a b c u0 u1 u2')
def red(expr_list):
    # list of 5 coeffs -> reduce mod theta^3 = -(c2 th^2 + c1 th + c0)
    r=list(expr_list)+[0]*(5-len(expr_list))
    for k in (4,3):
        t=r[k]; r[k]=0; r[k-1]-=t*c2; r[k-2]-=t*c1; r[k-3]-=t*c0
    return [sp.expand(x) for x in r[:3]]
def mul(u,v):
    r=[0]*5
    for i in range(3):
        for j in range(3): r[i+j]+=u[i]*v[j]
    return red(r)
def powq(u,e):
    # u^e numerically via sympy symbolic: use Frobenius linearity: compute images of basis
    pass
# Frobenius matrix: theta^q
def pw(v,e):
    res=[1,0,0]; base=v
    while e:
        if e&1: res=[x%q for x in mul(res,base)]
        base=[x%q for x in mul(base,base)]; e>>=1
    return res
th=[0,1,0]
F1=[ [1,0,0], pw(th,q), pw(pw(th,q),2) ]  # images of 1,th,th^2 under frob
def frob(u):
    return [sp.expand(sum(u[i]*F1[i][j] for i in range(3))) for j in range(3)]
def tr(x):
    # trace = x + x^q + x^{q^2}; take coefficient? trace is in k: compute full and take const coeff
    y=frob(x); z=frob(y)
    s=[x[i]+y[i]+z[i] for i in range(3)]
    return sp.expand(s[0])
U=[u0,u1,u2]; rho=[a,b,c]
z=[int(t) for t in sys.argv[2:5]]
B=tr(mul(mul(rho,z),mul(frob(U),frob(frob(U)))))
B=sp.Poly(B,u0,u1,u2)
inv2=pow(2,q-2,q)
A=sp.Matrix(3,3,lambda i,j: B.coeff_monomial(U[i]*U[j]) if i==j else B.coeff_monomial(U[i]*U[j])*inv2)
A=A.applyfunc(lambda e: sp.expand(e))
tvec=sp.Matrix([tr(mul(rho,[1 if k==i else 0 for k in range(3)])) for i in range(3)])
F=sp.expand((tvec.T*A.adjugate()*tvec)[0])
Fp=sp.Poly(F,a,b,c,modulus=q)
print("F=",Fp.as_expr())
print(sp.factor_list(Fp.as_expr(),modulus=q))
# sqrt z line form
