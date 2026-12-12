import sympy as sp
q,s,k,D=sp.symbols('q s k D',positive=True)
N=q**2+q+1
A=sp.Matrix([[N,s],[s,s]]); w=sp.Matrix([q+1,k])
inv=(w.T*A.inv()*w)[0]
beta=s*(q+1)/N; sig2=q*s*(N-s)/N**2; r=k-beta
X=N*sig2/(sig2+r**2)
print(sp.simplify(1/inv - X/(X+q)))
print(sp.simplify(inv - (N*r**2+s*(N-s)*(q+1)**2/N)/(s*(N-s))))
rho=X/(X+q); E=D+sp.Rational(1,2)
lhs=D*(D+1)-(rho*(D+(q+1)/2)**2-N/4)
g=E**2-X*E+(X+q**2+q)/4
print(sp.simplify(lhs*(X+q)/X - g))
Xs=sp.symbols('X')
gg=sp.Symbol('E')**2-Xs*sp.Symbol('E')+(Xs+q**2+q)/4
print(sp.factor(sp.discriminant(gg,sp.Symbol('E'))))
# R identity
b,c=sp.symbols('b c')
v=sp.Matrix([b,c]); R=N*b*(b+1)+s*c*(2*b+c+1)
e1=sp.Matrix([1,0])
print(sp.expand((v.T*A*v)[0]+(A*e1).dot(v)-R))
vp=v+e1/2
print(sp.expand((vp.T*A*vp)[0]-N/4-R))
import random
for _ in range(4):
    sub={q:random.randint(5,30)}; sub[s]=random.randint(10,60); sub[k]=random.randint(1,6); sub[D]=random.randint(10,400)
    print(sp.N(lhs.subs(sub)), sp.N(g.subs(sub)), sp.N((lhs/g).subs(sub)), sp.N(((X+q)/X).subs(sub)))
Xn=sp.Symbol('Xn')
lhs2=D*(D+1)-(Xn/(Xn+q)*(D+(q+1)/2)**2-N/4)
print(sp.factor(sp.simplify(lhs2*(Xn+q)/Xn)), '|||', sp.expand(g.subs(X,Xn)))
print(sp.simplify(lhs2*(Xn+q)/Xn - g.subs(X,Xn)))
