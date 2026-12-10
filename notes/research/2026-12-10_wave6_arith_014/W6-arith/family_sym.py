import sympy as sp
r=sp.Symbol('r',integer=True,positive=True)
q=3*r+1; N=q**2+q+1; s=2*q+3
t={1:2*N/3-3*q-1,2:3*q+1,3:0,4:N/3}
k=(3*r**2-3*r-4)/2
xin=[((r-2,4,0,2*r),4*r+1),((r,1,0,2*r+1),2*r+4)]
zo=[((2*r-3,6,0,r-1),r+2+k),((2*r-1,3,0,r),N-s-(r+2)-2*k),((2*r+1,0,0,r+1),k)]
ok=True
chk=lambda e: sp.expand(e)==0
ok&=chk(sum(c for a,c in xin)-s); ok&=chk(sum(c for a,c in zo)-(N-s))
for a,c in xin+zo: ok&=chk(sum(a)-(q+1))
for a,c in xin: ok&=chk(a[1]+2*a[2]+3*a[3]-(s-1))
for a,c in zo: ok&=chk(a[1]+2*a[2]+3*a[3]-(s-q-1))
for i in range(4):
    ok&=chk(sum(a[i]*c for a,c in xin)-(i+1)*t[i+1]); ok&=chk(sum(a[i]*c for a,c in zo)-(q-i)*t[i+1])
    for j in range(i,4):
        ok&=chk(sum(a[i]*a[j]*c for a,c in xin+zo)-(t[i+1]*t[j+1]+(q*t[i+1] if i==j else 0)))
print('all identities hold identically in r:',ok)
print('t:',[sp.factor(t[i]) for i in (1,2,3,4)],'k=',k, 'D=',sp.expand(t[2]+t[3]),'Dmax=',sp.expand((24*q+9)/8))
print('counts nonneg needs: k>=0 ->', sp.solve(3*r**2-3*r-4>=0), ' middle count', sp.factor(N-s-(r+2)-2*k))
