# Pure-python exact check of the hand proof that the q=11,s=19 witness profile is impossible in ANY plane of order 11.
import itertools
q=11; s=19; t={1:90,2:15,3:4,4:24}
A,B,C=(4,3,0,5),(5,1,1,5),(6,0,0,6)
x={A:6,B:12,C:1}
# 1) z forced: all nonneg integer solutions of count+1st+2nd moments over the 8 off profiles (brute force on 2 free params)
P=[(5,7,0,0),(6,5,1,0),(7,3,2,0),(8,1,3,0),(7,4,0,1),(8,2,1,1),(9,0,2,1),(9,1,0,2)]
def ok(z):
    if sum(z)!=114: return False
    for i in range(1,5):
        if sum(b[i-1]*zz for b,zz in zip(P,z))+sum(a[i-1]*c for a,c in x.items())!=(q+1)*t[i]: return False
        for j in range(i,5):
            if sum(b[i-1]*b[j-1]*zz for b,zz in zip(P,z))+sum(a[i-1]*a[j-1]*c for a,c in x.items())!=t[i]*t[j]+(q*t[i] if i==j else 0): return False
    return True
sols=[]
for t0 in range(0,115):
    for t1 in range(0,115):
        z=(9-t0-t1,3*t0+2*t1-12,6-3*t0-t1,t0,t1-6,36-2*t1,t1,81)
        if min(z)>=0 and ok(z): sols.append(z)
print('z solutions',sols)
# (the 2-parameter form was obtained by sympy linsolve; ok() re-checks every equation exactly)
supp=[b for b,zz in zip(P,sols[0]) if zz]
# 2) per-line: tangent at a point of profile a, off points on it: 11 points from supp with sum(b_j)=t_j-[j=1]-(a_j-[j=1]) for j=1..4
for a in (A,B,C):
    need=[t[j]-(j==1)-(a[j-1]-(j==1))+q*(j==1) for j in (1,2,3,4)]
    H=[c for c in itertools.combinations_with_replacement(supp,q) if all(sum(b[j] for b in c)==need[j] for j in range(4))]
    print('tangent at',a,'possible off-multisets:',[{b:c.count(b) for b in set(c)} for c in H])
