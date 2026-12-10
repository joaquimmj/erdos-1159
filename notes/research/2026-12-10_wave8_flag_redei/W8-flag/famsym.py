import sympy as sp
r=sp.symbols('r',integer=True,positive=True)
def solve_case(c, v0, v2, v4):
    q=3*r+1; k=(3*r**2-3*r-4)/2; nA=4*r+1; nB=2*r+4
    Z={0:k,1:r*(6*r+5),2:r+2+k}
    n={'TA':(r-2)*nA,'TB':r*nB,'AA':7*r+c,'AB':2*r+4-2*c,'BB':c,'F0':v0,'F2':v2,'F4':v4}
    o={'TA':q,'TB':q,'AA':q-1,'AB':q-1,'BB':q-1,'F0':q-3,'F2':q-3,'F4':q-3}
    sig={'TA':3*r,'TB':3*r+1,'AA':4*r-1,'AB':4*r,'BB':4*r+1,'F0':3*r,'F2':3*r-2,'F4':3*r-4}
    A={'TA':1,'TB':0,'AA':2,'AB':1,'BB':0,'F0':0,'F2':2,'F4':4}
    kind={'TA':1,'TB':1,'AA':2,'AB':2,'BB':2,'F0':4,'F2':4,'F4':4}
    y={l:sp.Symbol('y_'+l) for l in n}
    u={}
    for l in n:
        u[l,2]=y[l]; u[l,1]=n[l]*sig[l]-2*y[l]; u[l,0]=n[l]*o[l]-n[l]*sig[l]+y[l]
    eqs=[]
    for l in ('AA','AB','BB'): eqs.append(sp.Eq(u[l,0],0))
    for b in (0,1,2):
        for kk,cnt in ((1,2*r+1-2*b),(2,3*b),(4,r+1-b)):
            eqs.append(sp.Eq(sum(u[l,b] for l in n if kind[l]==kk),cnt*Z[b]))
        eqs.append(sp.Eq(sum(A[l]*u[l,b] for l in n),nA*Z[b]))
    sol=sp.solve(eqs,list(y.values()),dict=True)
    return n,u,y,sol
for name,(c,v0,v2,v4) in {'even':(0,r/2+1,2*r**2+4*r,r**2-sp.Rational(3,2)*r),'odd':(2,(r+1)/2,2*r**2+4*r+1,(2*r**2-3*r-1)/2)}.items():
    n,u,y,sol=solve_case(c,v0,v2,v4)
    print(name,'solutions:',sol)
    if sol:
        s0=sol[0]
        free=[v for v in y.values() if v not in s0]
        print(' free params',free)
        for key,val in u.items():
            print('  u',key,sp.factor(sp.simplify(val.subs(s0))))
