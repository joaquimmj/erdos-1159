import sympy as sp
exec(open('symb.py').read().split('# family b')[0])
k=sp.symbols('k',integer=True,nonnegative=True)
h=sp.Rational(1,2)
for name,rsub,par,e in [('even',2*k+4,0,None),('r=3mod4',4*k+3,1,0),('r=1mod4',4*k+5,1,2)]:
    r=rsub
    q=3*r+1; s=2*q+3; N=q*q+q+1
    t={4:(q*q+q+1)/sp.Integer(3),2:3*q+1,3:0}; t[1]=N-t[2]-t[4]
    kk=(3*r*r-3*r-4)*h
    A=(r-2,4,0,2*r); B=(r,1,0,2*r+1)
    beta=lambda b:(2*r+1-2*b,3*b,0,r+1-b)
    x={A:4*r+1,B:2*r+4}; z={beta(0):kk,beta(1):r*(6*r+5),beta(2):r+2+kk}
    if par==0:
        c=0; v0=r*h+1; v2=2*r*r+4*r; v4=(2*r*r-3*r)*h; Y=(6*r**3-11*r*r-4*r)/sp.Integer(4)
    else:
        c=2; v0=(r+1)*h; v2=2*r*r+4*r+1; v4=(2*r*r-3*r-1)*h; Y=(6*r**3-11*r*r-r+e)/sp.Integer(4)
    cls={'TA':(1,(A,)),'TB':(1,(B,)),'AA':(2,(A,A)),'AB':(2,(A,B)),'BB':(2,(B,B)),'F0':(4,(B,B,B,B)),'F2':(4,(A,A,B,B)),'F4':(4,(A,A,A,A))}
    n={'TA':(r-2)*(4*r+1),'TB':r*(2*r+4),'AA':7*r+c,'AB':2*r+4-2*c,'BB':c,'F0':v0,'F2':v2,'F4':v4}
    o={'TA':q,'TB':q,'AA':q-1,'AB':q-1,'BB':q-1,'F0':q-3,'F2':q-3,'F4':q-3}
    sig={'TA':3*r,'TB':3*r+1,'AA':4*r-1,'AB':4*r,'BB':4*r+1,'F0':3*r,'F2':3*r-2,'F4':3*r-4}
    y={l:n[l]*(sig[l]-o[l]) for l in ('AA','AB','BB')}; y['F4']=0; y['F2']=Y
    y['F0']=(3*r**3-4*r*r+r)*h-Y
    y['TA']=(12*r**3-33*r*r+19*r)*h-2*Y+(4 if par else 0); y['TB']=-3*r**3+11*r*r-8*r+2*Y-(4 if par else 0)
    u={}
    for l in cls:
        u2=y[l]; u1=n[l]*sig[l]-2*u2; u0=n[l]*o[l]-n[l]*sig[l]+u2
        for bb,val in ((2,u2),(1,u1),(0,u0)): u[(l,beta(bb))]=val
    vals=run(q,s,t,x,z,cls,n,u,'famA '+name,None)
    bad=[]
    for v in vals+list(t.values()):
        ex=sp.expand(sp.sympify(v))
        p=sp.Poly(ex,k) if ex.free_symbols else None
        if p is None:
            if ex<0 or not ex.is_integer: bad.append(ex)
            continue
        rts=[rt for rt in sp.real_roots(sp.Poly(ex*4,k)) if rt>0]
        if any(cf<0 for cf in p.all_coeffs()) and (ex.subs(k,0)<0 or rts): print(' inspect',ex,rts)
        for j in range(8):
            if not sp.sympify(ex.subs(k,j)).is_integer: bad.append(('int',ex,j))
    print(name,'issues',bad)
