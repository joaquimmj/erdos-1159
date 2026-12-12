import sympy as sp
r=sp.symbols('r')
q=3*r+1; N=q**2+q+1; s=2*q+3; k=(3*r**2-3*r-4)/2
t={1:6*r**2-3*r-2,2:9*r+4,3:0,4:3*r**2+3*r+1}
S=[(4*r+1,(r-2,4,0,2*r)),(2*r+4,(r,1,0,2*r+1))]
O=[(r+2+k,(2*r-3,6,0,r-1)),(r*(6*r+5),(2*r-1,3,0,r)),(k,(2*r+1,0,0,r+1))]
chk=[]
chk.append(sum(t.values())-N)
chk.append(sum(i*t[i] for i in t)-s*(q+1))
chk.append(sum(i*(i-1)*t[i] for i in t)-s*(s-1))
chk.append(sum(c for c,_ in S)-s); chk.append(sum(c for c,_ in O)-(N-s))
for c,a in S: chk+= [sum(a)-(q+1), sum((i)*a[i] for i in range(4))-(s-1)]
for c,a in O: chk+= [sum(a)-(q+1), sum((i+1)*a[i] for i in range(4))-s]
for i in range(4):
  chk.append(sum(c*a[i] for c,a in S)-(i+1)*t[i+1])
  chk.append(sum(c*a[i] for c,a in O)-(q-i)*t[i+1])
  for j in range(4):
    chk.append(sum(c*a[i]*a[j] for c,a in S+O)-(t[i+1]*t[j+1]+(q*t[i+1] if i==j else 0)))
print(len(chk),[sp.expand(x) for x in chk if sp.expand(x)!=0])
# D
print(sp.expand(t[2]+t[3]-(3*q+1)))
# integrality/nonneg for r
for rv in range(3,30):
  vals=[sp.sympify(x).subs(r,rv) for c,a in S+O for x in (c,)+a]
  assert all(v==int(v) and v>=0 for v in vals),rv
print('ok; k parity', [sp.Rational(3*rv*rv-3*rv-4,2) for rv in range(3,8)])
