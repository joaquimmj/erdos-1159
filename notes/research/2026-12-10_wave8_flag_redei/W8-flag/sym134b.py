import sympy as sp
r=sp.symbols('r')
q=3*r+2; s=2*q-1; N=q**2+q+1
t3=9*r+1; t4=r*(3*r-2)
nC=5*r+6; nE=r-3
cl={'TC':(1,1,0),'TE':(1,0,1),'CCC':(3,3,0),'CEE':(3,1,2),'CCCC':(4,4,0),'CCCE':(4,3,1),'CCEE':(4,2,2)}
w={'TC':(r+1)*nC,'TE':r*nE,'CCC':(11*r+23)/2,'CEE':7*(r-3)/2,'CCCC':(3*r**2+2*r+9)/2,'CCCE':(r+7)*(r-3),'CCEE':(r-3)*(r-11)/2}
# sanity S-side
a={'C':(r+1,0,4,2*r-2),'E':(r,0,7,2*r-4)}
for i in (1,3,4):
    for P,idx in (('C',1),('E',2)):
        lhs=sum(cl[c][idx]*w[c] for c in cl if cl[c][0]==i); rhs=a[P][i-1]*(nC if P=='C' else nE)
        assert sp.expand(lhs-rhs)==0,(i,P)
for (P,Q) in (('C','C'),('C','E'),('E','E')):
    ip,iq=(1 if P=='C' else 2),(1 if Q=='C' else 2)
    lhs=sum(cl[c][ip]*(cl[c][iq]-(1 if P==Q else 0))*w[c] for c in cl if cl[c][0]>1)
    rhs=(nC if P=='C' else nE)*((nC if Q=='C' else nE)-(1 if P==Q else 0))
    assert sp.expand(lhs-rhs)==0,(P,Q)
print('S-side ok')
ms=(0,1,2); off=lambda m:(2*r+3-m,0,3*m,r-2*m)
Z={0:(3*r**2+5*r+14)/2,1:6*(r**2+2*r-1),2:(r-3)*(3*r-2)/2}
assert sp.expand(sum(Z.values())-(N-s))==0
u={(c,m):sp.Symbol('u_%s_%d'%(c,m)) for c in cl for m in ms if not (cl[c][0]==3 and m==0)}
eqs=[]
for c,(i,kC,kE) in cl.items():
    a3=kC*4+kE*7; a4=kC*(2*r-2)+kE*(2*r-4)
    c3=t3-(1 if i==3 else 0)-(a3-(i if i==3 else 0)); c4=t4-(1 if i==4 else 0)-(a4-(i if i==4 else 0))
    L=[m for m in ms if (c,m) in u]
    eqs+= [sum(u[c,m] for m in L)-(q+1-i)*w[c], sum((3*m-(1 if i==3 else 0))*u[c,m] for m in L)-c3*w[c], sum((r-2*m-(1 if i==4 else 0))*u[c,m] for m in L)-c4*w[c]]
for m in ms:
    b=off(m)
    for i,bi in ((1,b[0]),(3,b[2]),(4,b[3])):
        eqs.append(sum(u[c,m] for c in cl if cl[c][0]==i and (c,m) in u)-bi*Z[m])
    eqs.append(sum(cl[c][1]*u[c,m] for c in cl if (c,m) in u)-nC*Z[m])
    eqs.append(sum(cl[c][2]*u[c,m] for c in cl if (c,m) in u)-nE*Z[m])
unk=list(u.values())
sol=sp.solve(eqs,unk,dict=True)
print('nsol',len(sol)); s0=sol[0]
print('free',[v for v in unk if v not in s0])
for v in unk: print(v,'=',sp.factor(s0.get(v,v)))
