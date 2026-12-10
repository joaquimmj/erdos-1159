import sympy as sp
exec(open('orb.py').read().split("for blow2")[0])
G,_,_=F(False)
Gs=sp.expand(G.subs(t4,(n*(n-1)/2-t2-3*t3)/6))
H=sp.expand(Gs.subs(b4,2-2*a))
print('on curve b4=2-2a:',sp.collect(H,[n,t2,t3]))
cn=H.coeff(n,1); c2=H.coeff(t2); c3=H.coeff(t3)
print('cn',sp.factor(cn),' c2',sp.factor(c2),' c3',sp.factor(c3))
# minimize c3 over b3
b3s=sp.solve(sp.diff(c3,b3),b3)[0]; print('opt b3',b3s, 'c3min',sp.factor(c3.subs(b3,b3s)))
