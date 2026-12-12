# check whether R mod (X^p-X) vanishes at Y=m for slopes in S (w>=2), projective triangle p=7
import sympy as sp, itertools
p=7
X,Y=sp.symbols('X Y')
# projective triangle: points (0,1,-a),(−a,0,1),(1,−a,0) a in squares incl 0 -> standard: a in {0} U squares
sq={(x*x)%p for x in range(1,p)}
pts=set()
for a in [0]+sorted(sq):
    for v in [(0,1,(-a)%p),((-a)%p,0,1),(1,(-a)%p,0)]:
        pts.add(v)
def norm(v):
    for c in v:
        if c%p: 
            inv=pow(c,-1,p); return tuple((x*inv)%p for x in v)
S={norm(v) for v in pts}
print(len(S))
# line z=0 points in S
linf=[v for v in S if v[2]==0]; print("w=",len(linf),linf)
A=[(v[0],v[1]) for v in S if v[2]==1]
R=sp.Poly(sp.prod([X-b+a*Y for a,b in A]),X,Y,modulus=p)
# check blocking & cap
P_=[norm(v) for v in itertools.product(range(p),repeat=3) if any(v)]
P_=list(set(P_))
loads=[sum(1 for q in S if (u[0]*q[0]+u[1]*q[1]+u[2]*q[2])%p==0) for u in P_]
print("loads range",min(loads),max(loads))
Q,r=sp.div(R,sp.Poly(X**p-X,X,Y,modulus=p))
for m in range(p):
    inS=(1,m,0) in S
    rm=sp.Poly(r.as_expr().subs(Y,m),X,modulus=p)
    print(m,"slope pt in S" if inS else "", "remainder zero" if rm.is_zero else "remainder NONZERO")
