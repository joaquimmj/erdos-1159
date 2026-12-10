import sympy as sp
r=sp.symbols('r')
R=r
def run(q,s,t,x,z,cls,w,u,name,rcond):
    N=q*q+q+1; ok=True
    def chk(e,tag):
        nonlocal ok
        e=sp.expand(e)
        if e!=0: ok=False; print(name,'FAIL',tag,e)
    Pin=list(x); Pout=list(z)
    chk(sum(x.values())-s,'x0'); chk(sum(z.values())-(N-s),'z0')
    for a in Pin: chk(sum(a[j]*1 for j in range(1,2))*0 + a[1]+2*a[2]+3*a[3]-(s-1),'prof')
    for b in Pout: chk(b[0]+2*b[1]+3*b[2]+4*b[3]-s,'oprof'); chk(sum(b)-(q+1),'osum')
    for a in Pin: chk(sum(a)-(q+1),'sum')
    for i in (1,2,3,4):
        chk(sum(w[c] for c in cls if cls[c][0]==i)-t[i],('F2',i))
        for a in Pin:
            chk(sum(w[c]*cls[c][1].count(a) for c in cls if cls[c][0]==i)-a[i-1]*x[a],('F1',i,a))
    for c,(i,M) in cls.items():
        B=[sum(y[j-1]-int(i==j) for y in M) for j in (1,2,3,4)]
        cc=[t[j]-int(i==j)-B[j-1] for j in (1,2,3,4)]
        chk(sum(u.get((c,b),0) for b in Pout)-(q+1-i)*w[c],('U1',c))
        for j in (1,2,3,4):
            chk(sum(u.get((c,b),0)*(b[j-1]-int(i==j)) for b in Pout)-w[c]*cc[j-1],('U2',c,j))
    for i in (1,2,3,4):
        for b in Pout:
            chk(sum(u.get((c,b),0) for c in cls if cls[c][0]==i)-z[b]*b[i-1],('U3',i,b))
    for i in (1,2,3,4):
        for j in (1,2,3,4):
            chk(sum(x[a]*a[i-1]*a[j-1] for a in Pin)+sum(z[b]*b[i-1]*b[j-1] for b in Pout)-(t[i]*t[j]+(q*t[i] if i==j else 0)),('P2',i,j))
    for a in Pin:
        for j in (1,2,3,4):
            chk(sum(w[c]*cls[c][1].count(a)*(sum(y[j-1] for y in cls[c][1])-a[j-1]) for c in cls)-x[a]*(j*t[j]-a[j-1]),('SS',a,j))
    for b in Pout:
        for j in (1,2,3,4):
            chk(sum(u.get((c,b),0)*sum(y[j-1] for y in cls[c][1]) for c in cls)-z[b]*j*t[j],('OS',b,j))
    for a in Pin:
        for a2 in Pin:
            chk(sum(w[c]*cls[c][1].count(a)*(cls[c][1].count(a2)-int(a==a2)) for c in cls)-x[a]*(x[a2]-int(a==a2)),('Q1',a,a2))
    for b in Pout:
        for a in Pin:
            chk(sum(u.get((c,b),0)*cls[c][1].count(a) for c in cls)-z[b]*x[a],('Q2',b,a))
    print(name,'identities ok' if ok else 'FAILED')
    vals=list(x.values())+list(z.values())+list(w.values())+list(u.values())
    return vals
# family b, r odd: substitute r=2k+11
q=3*r+2; s=2*q-1; N=q*q+q+1
t={1:N-(3*q-5)-(q-2)*(q-4)/sp.Integer(3),2:0,3:3*q-5,4:(q-2)*(q-4)/sp.Integer(3)}
C=(r+1,0,4,2*r-2); E=(r,0,7,2*r-4); off=lambda m:(2*r+3-m,0,3*m,r-2*m)
x={C:5*r+6,E:r-3}
z={off(0):(3*r*r+5*r+14)/sp.Integer(2), off(1):6*(r*r+2*r-1), off(2):(r-3)*(3*r-2)/sp.Integer(2)}
cls={'TC':(1,(C,)),'TE':(1,(E,)),'CCC':(3,(C,C,C)),'CEE':(3,(C,E,E)),'CCCC':(4,(C,C,C,C)),'CCCE':(4,(C,C,C,E)),'CCEE':(4,(C,C,E,E))}
h=sp.Rational(1,2)
w={'TC':(r+1)*(5*r+6),'TE':r*(r-3),'CCC':(11*r+23)*h,'CEE':7*(r-3)*h,'CCCC':(3*r*r+2*r+9)*h,'CCCE':(r+7)*(r-3),'CCEE':(r-3)*(r-11)*h}
uu={('TC',0):(3*R**3+45*R**2-84*R+270)*h,('TC',1):12*R**3+13*R**2+157*R-240,('TC',2):(3*R**3+15*R**2-150*R+234)*h,
   ('TE',0):(3*R**3-26*R**2+127*R-228)*h,('TE',1):23*R**2-145*R+228,('TE',2):(3*R**3-34*R**2+151*R-228)*h,
   ('CCC',1):(2*R+3)*(11*R+23)*h,('CCC',2):(R-3)*(11*R+23)*h,
   ('CEE',1):7*(R-3)*(2*R+5)*h,('CEE',2):7*(R-5)*(R-3)*h,
   ('CCCC',0):(3*R**3-11*R**2+58*R+12)*h,('CCCC',1):(3*R**3+37*R**2-83*R+3)*h,('CCCC',2):(3*R**3-23*R**2+50*R-24)*h,
   ('CCCE',0):5*R**2+20*R-105,('CCCE',1):3*R**3+6*R**2-87*R+126,
   ('CCEE',0):3*R**2-42*R+99,('CCEE',1):(3*R**3-49*R**2+197*R-231)*h}
u={(c,off(m)):v for (c,m),v in uu.items()}
vals=run(q,s,t,x,z,cls,w,u,'famB',None)
k=sp.symbols('k',integer=True,nonnegative=True)
bad=[]
for v in vals+list(t.values()):
    e=sp.expand(sp.sympify(v).subs(r,2*k+11))
    p=sp.Poly(e,k)
    # nonneg: all coeffs >= 0 after shift? else check numerically
    if any(cf<0 for cf in p.all_coeffs()):
        rts=[rt for rt in sp.real_roots(sp.Poly(e*2,k))]
        if any(rt> -1e-9 for rt in rts) and not all(e.subs(k,j)>=0 for j in range(0,60)): bad.append(e)
        elif any(rt>0 for rt in rts): print('check roots',e,rts)
    # integrality: check mod for k in 0..7
    for j in range(8):
        if not sp.sympify(e.subs(k,j)).is_integer: bad.append(('int',e,j))
print('famB nonneg/int issues',bad)
