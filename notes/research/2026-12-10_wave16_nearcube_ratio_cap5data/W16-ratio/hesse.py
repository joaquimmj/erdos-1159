import sys; sys.path.insert(0,'.')
from redei import *
from collections import Counter
p=7; w=2
S=[(1,0,0),(0,1,0),(0,0,1)]+[norm((1,pow(w,a,p),pow(w,b,p)),p) for a in range(3) for b in range(3)]
S=[norm(P,p) for P in S]; assert len(set(S))==12
ld=loads(S,p); print("load distribution",Counter(ld.values()))
# minimality: each point on a tangent
print("minimal:",all(any(ld[L]==1 and sum(a*b for a,b in zip(L,P))%p==0 for L in ld) for P in S))
aff=normalize(S,p); G,K=redei(aff,p)
d=max(deg(G),deg(K)); print("d =",d,"expected",len(S)-p-1)
vT=neg(K,p); vm=G
sq={x*x%p:x for x in range(p)}
def ratios(J):
    tr=(J[0][0]+J[1][1])%p; de=(J[0][0]*J[1][1]-J[0][1]*J[1][0])%p
    disc=(tr*tr-4*de)%p
    if de==0: return ('degenerate',tr,de)
    if disc in sq:
        r=sq[disc]; i2=pow(2,p-2,p); l1=(tr+r)*i2%p; l2=(tr-r)*i2%p
        return ('ratio',sorted({l1*pow(l2,p-2,p)%p, l2*pow(l1,p-2,p)%p}), 'semisimple?' , (J[0][1]%p,J[1][0]%p,(J[0][0]-J[1][1])%p))
    return ('nonsplit',tr,de)
res=Counter()
for T in range(p):
    for m in range(p):
        if ev(G,T,m,p)==0 and ev(K,T,m,p)==0:
            k=sum(1 for (a,b) in aff if (T+a*m-b)%p==0)
            J=[[ev(dT(vT,p),T,m,p),ev(dm(vT,p),T,m,p)],[ev(dT(vm,p),T,m,p),ev(dm(vm,p),T,m,p)]]
            r=ratios(J); res[(k,str(r[:2]))]+=1
for k,v in sorted(res.items()): print(k,v)
a,b=ppower(vT,vm,p)
wedge=add(pmul(a,vm,p),neg(pmul(b,vT,p),p),p)
print("p-closed (v^p ^ v == 0):",iszero(wedge))
# v^p = f v ? f = a/vT
import sympy
Tt,mm=sympy.symbols('T m')
def tosym(A): return sum(int(A[i,j])*Tt**int(i)*mm**int(j) for i,j in zip(*np.nonzero(A)))
f=sympy.cancel(tosym(a)/tosym(vT)) if not iszero(vT) else None
fp=sympy.Poly(sympy.numer(f),Tt,mm,modulus=p); fd=sympy.Poly(sympy.denom(f),Tt,mm,modulus=p)
print("v^p = f v, f numerator deg",fp.total_degree(),"denominator deg",fd.total_degree())
A=sympy.Poly(tosym(a),Tt,mm,modulus=p); B=sympy.Poly(tosym(vT),Tt,mm,modulus=p)
g=sympy.gcd(A,B); q,r=sympy.div(A,B)
print("vT | (v^p)_T mod p:",r.is_zero,"; f total degree:",q.total_degree())
