import sys; sys.path.insert(0,'.')
from indep import *
F,S=load(sys.argv[1]); q=F.q; P=points(q); Ss=set(S); n=len(S)
lines=P
ld={l:sum(1 for x in S if F.dot(l,x)==0) for l in lines}
print("q",q,"n",n,"loads",min(ld.values()),max(ld.values()))
def line(a,b): return F.norm(F.cross(a,b))
prof={x:tuple(sorted(ld[l] for l in lines if F.dot(l,x)==0)) for x in S}
def det3(a,b,c): return F.dot(a,F.cross(b,c))
# matrix ops
def matvec(Mx,v):
    A,M=F.A,F.M
    return tuple(A[A[M[Mx[i][0]][v[0]]][M[Mx[i][1]][v[1]]]][M[Mx[i][2]][v[2]]] for i in range(3))
def frame(T):
    # matrix with columns c_i*T_i (i<3) such that sends e1,e2,e3,(1,1,1) to T1..T4
    # solve [T1 T2 T3] c = T4 via adjugate: c_i = det with T4 replacing column i
    T1,T2,T3,T4=T
    c=[det3(T4,T2,T3),det3(T1,T4,T3),det3(T1,T2,T4)]
    cols=[tuple(F.M[c[i]][x] for x in T[i]) for i in range(3)]
    return [[cols[j][i] for j in range(3)] for i in range(3)]
def inv3(Mx):
    cols=[tuple(Mx[i][j] for i in range(3)) for j in range(3)]
    # inverse up to scalar = adjugate: rows are cross products of columns
    return [list(F.cross(cols[1],cols[2])),list(F.cross(cols[2],cols[0])),list(F.cross(cols[0],cols[1]))]
def mul(X,Y):
    A,M=F.A,F.M
    return [[A[A[M[X[i][0]][Y[0][j]]][M[X[i][1]][Y[1][j]]]][M[X[i][2]][Y[2][j]]] for j in range(3)] for i in range(3)]
# base: 4 points in general position
import itertools
B=None
for c in itertools.combinations(S,4):
    if all(det3(*t)!=0 for t in itertools.combinations(c,3)): B=c;break
FBinv=inv3(frame(B))
lB={(i,j):ld[line(B[i],B[j])] for i in range(4) for j in range(i+1,4)}
auts=[]
for T1 in S:
    if prof[T1]!=prof[B[0]]: continue
    for T2 in S:
        if T2==T1 or prof[T2]!=prof[B[1]] or ld[line(T1,T2)]!=lB[(0,1)]: continue
        for T3 in S:
            if T3 in (T1,T2) or prof[T3]!=prof[B[2]] or det3(T1,T2,T3)==0: continue
            if ld[line(T1,T3)]!=lB[(0,2)] or ld[line(T2,T3)]!=lB[(1,2)]: continue
            for T4 in S:
                if T4 in (T1,T2,T3) or prof[T4]!=prof[B[3]]: continue
                if det3(T1,T2,T4)==0 or det3(T1,T3,T4)==0 or det3(T2,T3,T4)==0: continue
                if ld[line(T1,T4)]!=lB[(0,3)] or ld[line(T2,T4)]!=lB[(1,3)] or ld[line(T3,T4)]!=lB[(2,3)]: continue
                g=mul(frame((T1,T2,T3,T4)),FBinv)
                if all(F.norm(matvec(g,x)) in Ss for x in S): auts.append(g)
print("stab order",len(auts))
# element orders
def order(g):
    I=None; h=g
    for k in range(1,2000):
        # h scalar?
        d=h[0][0] if h[0][0] else None
        if all(h[i][j]==0 for i in range(3) for j in range(3) if i!=j) and h[0][0]==h[1][1]==h[2][2]: return k
        h=mul(h,g)
from collections import Counter
print("orders",sorted(Counter(order(g) for g in auts).items()))
