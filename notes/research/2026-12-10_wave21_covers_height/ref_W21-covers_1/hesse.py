import sys; sys.path.insert(0,'../W21-covers')
from ident import closed, direct
from fractions import Fraction as Fr
import itertools
# Hesse: points of AG(2,3); 12 lines = the 12 lines of AG(2,3); 9 quadruple points (dual picture): use dual Hesse: lines<->points
# Build abstractly: 12 lines grouped as 4 parallel classes of 3; the 9 four-points = AG(2,3) points; each line of AG(2,3) gives incidence.
P=[(x,y) for x in range(3) for y in range(3)]
lines=[]
for d in [(1,0),(0,1),(1,1),(1,2)]:
    seen=set()
    for p in P:
        L=frozenset(((p[0]+t*d[0])%3,(p[1]+t*d[1])%3) for t in range(3))
        if L not in seen: seen.add(L); lines.append(L)
# arrangement: 12 lines; 4-points = ? In Hesse arrangement the 9 flexes lie on 4 lines each (the 12 lines = AG lines through flexes). Lines meet: two lines through a common flex meet there; parallel lines meet at the 12 double points? each parallel class of 3 lines: 3 pairs -> 12 double points total.
def build(N):
    deg=[1]*12+[3]*N; pts=[]
    for p in P: pts.append(set([i for i,L in enumerate(lines) if p in L]+[12+j for j in range(N)]))
    for i,j in itertools.combinations(range(12),2):
        if not (lines[i]&lines[j]): pts.append({i,j})
    return deg,pts
for (a,c,N) in [(Fr(1,2),Fr(1,10),1),(Fr(9,10),Fr(1,100),2),(Fr(1,1),Fr(1,5),3)]:
    deg,pts=build(N); B=list(range(9)); u=N*c
    w=[a]*12+[c]*N
    W=4*a+u; b={p:min(max(2-W/2,0),1) for p in B}
    g1=closed(deg,w,pts,B,b); g2=direct(deg,w,pts,B,b)
    v=max(2*a+u/2-2,0)
    print("a",a,"c",c,"N",N,"closed",g1,float(g1),"direct",float(g2),"claimed 9(u/2-v)^2 =",float(9*(u/2-v)**2), "18u(1-a)-9u^2/4+9v^2 =",float(18*u*(1-a)-Fr(9,4)*u*u+9*v*v))
