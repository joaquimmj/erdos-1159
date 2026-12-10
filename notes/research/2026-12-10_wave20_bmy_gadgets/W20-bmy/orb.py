import sympy as sp
n,t2,t3,t4,a,b2,b3,b4=sp.symbols('n t2 t3 t4 a b2 b3 b4')
# Y = Bl of P^2 at all k-points with k in {3,4} (double points: option to blow up with coefficient b2)
def F(blow2):
    T={2:t2,3:t3,4:t4}; B={2:b2,3:b3,4:b4}
    ks=[2,3,4] if blow2 else [3,4]
    s=sum(T[k] for k in ks)
    eY=3+s
    f1=2*t2+3*t3+4*t4
    eD= 2*n + 2*s - ((0 if blow2 else t2) + sum(k*T[k] for k in ks))
    eorb = eY - eD + (1-a)*(2*n - f1) + sum((1-B[k])*(2-k)*T[k] for k in ks) \
         + (0 if blow2 else t2*(1-a)**2) + sum(k*T[k]*(1-a)*(1-B[k]) for k in ks)
    KD2 = (n*a-3)**2 - sum((1+B[k]-a*k)**2*T[k] for k in ks)
    return sp.expand(3*eorb-KD2), eorb, KD2
for blow2 in [False,True]:
    G,eo,kd=F(blow2)
    print('blow2',blow2); print(' 3e-(K+D)^2 =',sp.collect(G,[t2,t3,t4,n]))
# sanity: Hirzebruch choice a=1/2,b3=1/2... check known: Hirzebruch t2+3/4t3>=n+sum(k-4)t_k
G,_,_=F(False)
for (aa,bb3,bb4) in [(sp.Rational(1,2),sp.Rational(1,2),1),(sp.Rational(2,3),sp.Rational(2,3),sp.Rational(2,3))]:
    print(aa,bb3,bb4, sp.collect(sp.expand(G.subs({a:aa,b3:bb3,b4:bb4})),[t2,t3,t4,n]))
# substitute count identity t4=(n(n-1)/2 - t2 - 3t3)/6
Gs=sp.expand(G.subs(t4,(n*(n-1)/2-t2-3*t3)/6))
print('after count:',sp.collect(Gs,[n,t2,t3]))
print('n^2 coeff factored:',sp.factor(Gs.coeff(n,2)))
