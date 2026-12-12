#!/usr/bin/env python3
"""W14-segre: generalised Segre lemma of tangents -- numerical checks.
Usage: python3 -I glt.py  (reads witness files from /home/user/erdos-1159/results)"""
import itertools, random, sys
from collections import Counter
R='/home/user/erdos-1159/results/'
def norm(v,p):
    v=[x%p for x in v]
    for x in v:
        if x:
            i=pow(x,-1,p); return tuple(y*i%p for y in v)
    raise ValueError
def plane(p):
    pts=sorted({norm(v,p) for v in itertools.product(range(p),repeat=3) if any(v)})
    return pts
def dot(a,b,p): return (a[0]*b[0]+a[1]*b[1]+a[2]*b[2])%p
def load(path,p):
    S=[]
    for l in open(path):
        l=l.strip()
        if l and not l.startswith('#'): S.append(norm(map(int,l.split()),p))
    return S
def cross(a,b,p): return norm((a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]),p)
def det3(a,b,c,p):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))%p

def thm1(w,p,A,B,C):
    """General Menelaus-Wilson identity for integer weight w (dict point->int)
    in frame A=e1,B=e2,C=e3 (normalised representatives)."""
    M=lambda x,y,z: norm(tuple(x*A[i]+y*B[i]+z*C[i] for i in range(3)),p)
    W=lambda x,y,z: w.get(M(x,y,z),0)
    e=lambda b,k: pow(b,k%(p-1),p)
    L=1
    for a in range(1,p):
        L=L*e(a,sum(W(x,a,1) for x in range(p)))%p      # vertex A: lines y=a z
        L=L*e(a,sum(W(1,y,a) for y in range(p)))%p      # vertex B: lines z=b x
        L=L*e(a,sum(W(a,1,z) for z in range(p)))%p      # vertex C: lines x=c y
    Rr=1
    for t in range(1,p):
        Rr=Rr*e(t,W(0,t,1))%p      # BC side, param y/z
        Rr=Rr*e(t,-W(t,0,1))%p     # CA side, param z/x = 1/x
        Rr=Rr*e(t,W(t,1,0))%p      # AB side, param x/y
    return L==Rr

def analyse(name,S,p,C,ntri=300):
    pts=plane(p); Sset=set(S); s=len(S); q=p
    n={L:sum(1 for P in S if dot(L,P,p)==0) for L in pts}
    hist=Counter(n.values())
    # Theorem 1 on random frames, with the set weight and random integer weights
    rnd=random.Random(1)
    ok1=True
    for _ in range(40):
        while True:
            A,B,Cc=rnd.sample(pts,3)
            if det3(A,B,Cc,p): break
        ok1&=thm1({P:1 for P in S},p,A,B,Cc)
        wr={P:rnd.randint(-3,3) for P in rnd.sample(pts,25)}
        ok1&=thm1(wr,p,A,B,Cc)
    # GLT coordinate free: D_P(X)=prod_{l through P, X not on l} l(X)^{n_l-2}
    linesthru={P:[L for L in pts if dot(L,P,p)==0] for P in S}
    def D(P,X):
        v=1
        for L in linesthru[P]:
            if dot(L,X,p)==0: continue
            v=v*pow(dot(L,X,p),(n[L]-2)%(p-1),p)%p
        return v
    two=lambda P,Q: n[cross(P,Q,p)]==2
    tri=[t for t in itertools.combinations(S,3) if det3(*t,p) and two(t[0],t[1]) and two(t[1],t[2]) and two(t[0],t[2])]
    ok2=True; want=(-1)**((s-q-1)%2)%p
    for (A,B,Cc) in tri[:ntri]:
        lhs=D(A,Cc)*D(B,A)*D(Cc,B)%p; rhs=D(A,B)*D(B,Cc)*D(Cc,A)%p
        ok2&= lhs==want*rhs%p
    # degrees
    h=[sum(abs(n[L]-2) for L in linesthru[P]) for P in S]
    N2=[sum(1 for L in linesthru[P] if n[L]==2) for P in S]
    defi=[sum(C-n[L] for L in linesthru[P]) for P in S]
    # bad incidences for each n0, vs bound
    bad={n0:sum(n[L] for L in pts if n[L]!=n0) for n0 in range(1,C+1)}
    bound={n0:(s*(s-1) if n0==1 else (n0-1)*q*(q-2*n0+2))/C**2 for n0 in range(1,C+1)}
    print(f"{name}: q={q} C={C} s={s} hist={dict(sorted(hist.items()))}")
    print(f"  Thm1 (Menelaus-Wilson, set + random integer weights, 40 frames): {ok1}")
    print(f"  GLT on {min(len(tri),ntri)} of {len(tri)} 2-secant triangles, constant (-1)^(s-q-1)={want if want==1 else -1}: {ok2}")
    print(f"  h_A=sum|n-2| min/avg/max = {min(h)}/{sum(h)/s:.1f}/{max(h)}  (s-q-2={s-q-2}); deficiency deg (C-1)(q+1)-s+1={(C-1)*(q+1)-s+1}")
    print(f"  #2-secants through A min/avg/max = {min(N2)}/{sum(N2)/s:.1f}/{max(N2)};  #A with N2(A)>=h_A+2: {sum(1 for a,b in zip(N2,h) if a>=b+2)}")
    print(f"  bad incidences B(n0) / avg per vertex: "+", ".join(f"{k}:{bad[k]}/{bad[k]/s:.1f}(>= {bound[k]:.0f})" for k in bad))
    return ok1 and ok2

def conic_line(p):
    # conic x^2 = y z union the line x=0 ... a 'type [1..3] mod p set containing a line'
    pts=plane(p); return [P for P in pts if (P[0]*P[0]-P[1]*P[2])%p==0 or P[0]==0]

if __name__=='__main__':
    allok=True
    for f,p,C in [('q7_cap4.txt',7,4),('q11_cap4.txt',11,4),('q13_cap5.txt',13,5),('q17_cap5.txt',17,5),('q19_cap5.txt',19,5)]:
        allok&=analyse(f,load(R+f,p),p,C)
    for p in (7,11,13):
        allok&=analyse(f'line+conic(external line? no: x=0 secant-free?) p={p}',conic_line(p),p,p+3)
    # W13-signedsat type-A integer object at q=5 (1_T - delta_x)
    p=5; T=[(0,1,0),(0,1,4),(1,0,0),(1,0,1),(1,0,2),(1,0,3),(1,0,4),(1,1,0),(1,1,4),(1,2,0),(1,2,2),(1,3,1),(1,3,3),(1,4,3),(1,4,4)]
    w={norm(P,p):1 for P in T}; w[(0,0,1)]=-1
    pts=plane(p); rnd=random.Random(2); ok=True
    for _ in range(200):
        while True:
            A,B,Cc=rnd.sample(pts,3)
            if det3(A,B,Cc,p): break
        ok&=thm1(w,p,A,B,Cc)
    print('type-A pseudo-object q=5 satisfies Thm1 on 200 frames:',ok); allok&=ok
    print('ALL OK' if allok else 'SOME FAIL')
