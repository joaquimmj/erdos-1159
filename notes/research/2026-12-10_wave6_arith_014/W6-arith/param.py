import sympy as sp
q,S2,R2=sp.symbols('q S2 R2')
N=q**2+q+1; s=2*q+3; t={1:2*N/3-3*q-1,2:3*q+1,3:0,4:N/3}
nin=s; nout=N-s; S1=4*t[4]; R1=(q-3)*t[4]
def ain(y): return {1:2*y-q-1,2:2*q+2-3*y,3:0,4:y}
def aout(z): return {1:2*z-1,2:q+2-3*z,3:0,4:z}
y=sp.Symbol('y')
def moment(f, n, M1, M2):
    p=sp.Poly(sp.expand(f),y); c=p.all_coeffs()[::-1]+[0,0,0]
    return c[0]*n+c[1]*M1+c[2]*M2
eqs=[]
for i in (1,2,4):
  for j in (1,2,4):
    if j<i: continue
    lhs=moment(ain(y)[i]*ain(y)[j],nin,S1,S2)+moment(aout(y)[i]*aout(y)[j],nout,R1,R2)
    eqs.append(sp.simplify(lhs-(t[i]*t[j]+(q*t[i] if i==j else 0))))
# also first moments check
print([sp.simplify(moment(ain(y)[i],nin,S1,0)-i*t[i]) for i in (1,2,4)],[sp.simplify(moment(aout(y)[i],nout,R1,0)-(q+1-i)*t[i]) for i in (1,2,4)])
sol=sp.solve(eqs,[S2,R2],dict=True); print(sol)
for e in eqs: print(sp.factor(e))
