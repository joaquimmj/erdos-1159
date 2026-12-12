import pickle, sympy as sp; from pg import *
from collections import Counter
p=13; S=[norm(x,p) for x in load('/home/user/erdos-1159/results/q13_cap5_illes_pisinger24.txt')]
Sset=set(S); Ls=lines(p); P=points(p)
found=pickle.load(open('cub.pkl','rb')); v,on=list(found.items())[0]
mons=[(i,j,3-i-j) for i in range(4) for j in range(4-i)]
X,Y,Z=sp.symbols('X Y Z')
F=sum(c*X**a*Y**b*Z**cc for c,(a,b,cc) in zip(v,mons))
f=lambda e,x: int(e.subs({X:x[0],Y:x[1],Z:x[2]}))%p
Ept=[x for x in P if f(F,x)==0]; print('E pts',len(Ept), set(Ept)<=Sset)
gr=[sp.diff(F,t) for t in (X,Y,Z)]
print('rational singular',[x for x in Ept if all(f(g,x)==0 for g in gr)])
H=sp.Matrix(3,3,lambda i,j: sp.diff(F,[X,Y,Z][i],[X,Y,Z][j])).det()
print('flexes',sum(1 for x in Ept if f(H,x)==0))
# geometric smoothness: Groebner over GF(13) of F and partials, in affine charts
for chart in [{Z:1},{Y:1,Z:0},{X:1,Y:0,Z:0}]:
    eqs=[sp.expand(e.subs(chart)) for e in [F]+gr]
    vs=[t for t in (X,Y,Z) if t not in chart]
    eqs=[e for e in eqs if e!=0]
    if vs:
        G=sp.groebner(eqs,*vs,modulus=p); print('chart',chart,'GB',list(G.exprs)[:3])
    else: print('chart',chart,[e%p for e in eqs])
Es=set(Ept)
ext=[L for L,M in Ls.items() if not (M&Es)]
print('external lines',len(ext))
off=[x for x in P if x not in Es]; print('off pts',len(off))
c={x:sum(1 for L in ext if x in Ls[L]) for x in off}
print(Counter(c.values()))
R=[x for x in S if x not in Es]; print('R',R,[c[x] for x in R])
top=sorted(off,key=lambda x:-c[x])[:6]; print('top6 set == R',set(top)==set(R), 'max',max(c.values()), 'count at max',sum(1 for x in off if c[x]==max(c.values())))
cov=Counter(); 
for L in ext:
    cov[sum(1 for x in R if x in Ls[L])]+=1
print('R-coverage of external lines',cov)
