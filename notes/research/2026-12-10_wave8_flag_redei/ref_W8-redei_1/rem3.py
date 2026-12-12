import itertools
p=7
def norm(v):
    for c in v:
        if c%p:
            inv=pow(c,-1,p); return tuple((x*inv)%p for x in v)
def run(S,label):
    S={norm(v) for v in S}
    A=[((v[0]*pow(v[2],-1,p))%p,(v[1]*pow(v[2],-1,p))%p) for v in S if v[2]!=0]
    w=sum(1 for v in S if v[2]==0)
    P_=list({norm(v) for v in itertools.product(range(p),repeat=3) if any(v)})
    loads=[sum(1 for q in S if (u[0]*q[0]+u[1]*q[1]+u[2]*q[2])%p==0) for u in P_]
    print(len(A),label,"s=",len(S),"w=",w,"(0,1,0) in S:",(0,1,0) in S,"loads",min(loads),max(loads))
    # R as dict: poly in X with coeffs poly in Y (list of coeff lists)
    # represent bivariate poly as dict (i,j)->coef for X^i Y^j
    R={(0,0):1}
    for a,b in A:
        f={(1,0):1,(0,0):(-b)%p,(0,1):a%p}
        g={}
        for (i,j),c in R.items():
            for (k,l),d in f.items():
                g[(i+k,j+l)]=(g.get((i+k,j+l),0)+c*d)%p
        R={k:v for k,v in g.items() if v}
    # reduce X-degree mod X^p - X  (X^i -> X^{i-p+1} for i>=p, repeatedly)
    r=dict(R)
    changed=True
    while changed:
        changed=False
        for (i,j) in list(r):
            if i>=p and r.get((i,j),0):
                c=r.pop((i,j)); k=(i-p+1,j); r[k]=(r.get(k,0)+c)%p; changed=True
        r={k:v for k,v in r.items() if v}
    for m in range(p):
        rm={}
        for (i,j),c in r.items(): rm[i]=(rm.get(i,0)+c*pow(m,j,p))%p
        nz=any(v for v in rm.values())
        print("  m",m,"slope pt in S" if (1,m,0) in S else "            ","rem nonzero" if nz else "rem zero")
# projective triangle
sq={(x*x)%p for x in range(1,p)}
pts=set()
for a in [0]+sorted(sq):
    for v in [(0,1,(-a)%p),((-a)%p,0,1),(1,(-a)%p,0)]: pts.add(v)
run(pts,"triangle")

import random
random.seed(1)
# random minimal cap-4 blocking sets with (0,1,0) in S and w>=2 on z=0
P_=list({norm(v) for v in itertools.product(range(p),repeat=3) if any(v)})
Ls=P_
def loads(S): return [sum(1 for q in S if (u[0]*q[0]+u[1]*q[1]+u[2]*q[2])%p==0) for u in Ls]
found=0
for trial in range(3000):
    S=set(P_); order=P_[:]; random.shuffle(order)
    for q in order:
        T=S-{q}
        if min(loads(T))>=1: S=T
    if max(loads(S))<=4 and (0,1,0) in S and sum(1 for v in S if v[2]==0)>=2:
        run(S,"randmin"); found+=1
        if found>=2: break
