from monoid import *
p=13
S=minimalize([norm(s,p) for s in read('/home/user/erdos-1159/results/q13_cap5_illes_pisinger24.txt')],p); L=loads(S,p)
Y=(1,0,1)
tang=[l for l in pts(p) if L[l]==1 and (Y[0]*l[0]+Y[1]*l[1]+Y[2]*l[2])%p==0]
ell=tang[0]; P=[s for s in S if (s[0]*ell[0]+s[1]*ell[1]+s[2]*ell[2])%p==0][0]
A,aff,Qp,Sp_=QS(S,p,P,ell)
Yi=norm(tuple(int(t)%p for t in A*sp.Matrix(Y)),p); m=Yi[1]; print('Yi',Yi)
q=sp.Poly(Qp.as_expr().subs({T:c,Mv:m}),c,modulus=p); s_=sp.Poly(Sp_.as_expr().subs({T:c,Mv:m}),c,modulus=p)
print('deg Q',Qp.total_degree(),'deg S',Sp_.total_degree())
print('q',sp.factor_list(q)); print('s',sp.factor_list(s_))
for cc in range(p):
    k=sum(1 for (a,b) in aff if (b-m*a-cc)%p==0)
    print(cc,k,end='; ')
