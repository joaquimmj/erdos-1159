import sys,itertools; sys.path.insert(0,".")
from curvestruct import *
p=13
coef={(0, 0, 3): 2, (0, 1, 2): 11, (0, 2, 1): 0, (0, 3, 0): 12, (1, 0, 2): 8, (1, 1, 1): 7, (1, 2, 0): 9, (2, 0, 1): 6, (2, 1, 0): 12, (3, 0, 0): 1}
F=lambda x,y,z: sum(c*pow(x,a,p)*pow(y,b,p)*pow(z,cc,p) for (a,b,cc),c in coef.items())%p
A=allpoints(p)
Z=[q for q in A if F(*q)==0]
print('points on cubic',len(Z))
# line components
for l in A:
    on=[q for q in A if (q[0]*l[0]+q[1]*l[1]+q[2]*l[2])%p==0]
    if all(F(*q)==0 for q in on): print('line comp',l)
# singular points: gradient
def d(i):
    out={}
    for (a,b,c),v in coef.items():
        e=[a,b,c]
        if e[i]==0: continue
        k=e[i]; e[i]-=1; out[tuple(e)]=(out.get(tuple(e),0)+k*v)%p
    return out
G=[d(i) for i in range(3)]
ev=lambda co,q: sum(c*pow(q[0],a,p)*pow(q[1],b,p)*pow(q[2],cc,p) for (a,b,cc),c in co.items())%p
print('sing F13 pts',[q for q in Z if all(ev(g,q)==0 for g in G)])
p_,pts=load('/home/user/erdos-1159/results/q13_cap5_illes_pisinger24.txt')
print('S on cubic', sum(F(*q)==0 for q in pts))
Zs=set(Z); extra=[q for q in pts if F(*q)!=0]
print('extra',extra)
def online(l,q): return (q[0]*l[0]+q[1]*l[1]+q[2]*l[2])%p==0
miss=[l for l in A if not any(online(l,q) for q in Z)]
print('lines missing cubic',len(miss))
for q in extra:
    print(q, 'ext lines through', sum(online(l,q) for l in miss))
# loads distribution
from collections import Counter
print(Counter(sum(online(l,q) for q in pts) for l in A))
print(Counter(sum(online(l,q) for q in Z) for l in A))
# extras on a conic?
ms2=monos(2); M=[evalrow(q,ms2,p) for q in extra]; print('rank extras conic eval',rank_mod(M,p),'(6 => no conic)')
# ext-line count per off-curve point distribution
off=[q for q in A if F(*q)!=0]
from collections import Counter
print('ext(Q) distribution', Counter(sum(online(l,q) for l in miss) for q in off))
# collinearity among extras
for tri in itertools.combinations(extra,3):
    M=[list(t) for t in tri]
    det=(M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))%p
    if det==0: print('collinear',tri)
# Hessian / flexes: count flex points via hessian
import sympy as sp
x,y,z=sp.symbols('x y z')
Fs=sum(c*x**a*y**b*z**cc for (a,b,cc),c in coef.items())
H=sp.Matrix(3,3,lambda i,j: sp.diff(Fs,[x,y,z][i],[x,y,z][j])).det()
Hp=sp.Poly(H,x,y,z,modulus=p)
fl=[q for q in Z if Hp.eval(dict(zip((x,y,z),q)))%p==0]
print('rational flexes',len(fl))
