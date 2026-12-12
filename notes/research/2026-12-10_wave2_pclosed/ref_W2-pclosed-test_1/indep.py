# Independent re-implementation (prime p only), with choice of (Q, tangent line) and arbitrary projective frame.
import itertools, random, json, sys
from collections import defaultdict
def pg(p):
    pts=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    lines=[[i for i,P in enumerate(pts) if (l[0]*P[0]+l[1]*P[1]+l[2]*P[2])%p==0] for l in pts]
    return pts,lines
def dot(u,v,p): return sum(a*b for a,b in zip(u,v))%p
def det3(M,p):
    (a,b,c),(d,e,f),(g,h,i)=M
    return (a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g))%p
# polys as dict {(i,j):c}
def pm(A,B,p):
    R=defaultdict(int)
    for (i,j),a in A.items():
        for (k,l),b in B.items(): R[(i+k,j+l)]=(R[(i+k,j+l)]+a*b)%p
    return {k:v for k,v in R.items() if v}
def pa(A,B,p,s=1):
    R=dict(A)
    for k,v in B.items(): R[k]=(R.get(k,0)+s*v)%p
    return {k:v for k,v in R.items() if v}
def dT(A,p): return {(i-1,j):(i*c)%p for (i,j),c in A.items() if i and (i*c)%p}
def dm(A,p): return {(i,j-1):(j*c)%p for (i,j),c in A.items() if j and (j*c)%p}
def foliation(p,S,pts,lines,Qi,tl,rng):
    # random projective frame with Q on X=0 and tangent line as Z=0
    l=pts[tl]; qv=pts[Qi]
    while True:
        xf=tuple(rng.randrange(p) for _ in range(3))
        yf=tuple(rng.randrange(p) for _ in range(3))
        if any(xf) and dot(xf,qv,p)==0 and det3([xf,yf,l],p): break
    aff=[]
    for i in S:
        if i==Qi: continue
        v=pts[i]; X,Y,Z=dot(xf,v,p),dot(yf,v,p),dot(l,v,p)
        assert Z
        iz=pow(Z,p-2,p); aff.append((X*iz%p,Y*iz%p))
    H={(0,0):1}
    for a,b in aff: H=pm(H,{(1,0):1,(0,1):a,(0,0):(-b)%p},p)
    G={};K={};R=dict(H)
    for (i,j),c in sorted(H.items(),reverse=True):
        pass
    # reduce T then m
    changed=True
    while True:
        big=[k for k in R if k[0]>=p]
        if not big: break
        (i,j)=max(big); c=R.pop((i,j))
        G[(i-p,j)]=(G.get((i-p,j),0)+c)%p; R[(i-p+1,j)]=(R.get((i-p+1,j),0)+c)%p
    while True:
        big=[k for k in R if k[1]>=p and R[k]]
        if not big: break
        (i,j)=max(big,key=lambda k:k[1]); c=R.pop((i,j))
        K[(i,j-p)]=(K.get((i,j-p),0)+c)%p; R[(i,j-p+1)]=(R.get((i,j-p+1),0)+c)%p
    assert not any(R.values()), "not blocking"
    G={k:v for k,v in G.items() if v}; K={k:v for k,v in K.items() if v}
    A={k:(-v)%p for k,v in K.items()}; B=G
    return A,B
def pclosed(A,B,p):
    def ap(X): return pa(pm(A,dT(X,p),p),pm(B,dm(X,p),p),p)
    a={(1,0):1}; b={(0,1):1}
    for _ in range(p): a=ap(a); b=ap(b)
    w=pa(pm(A,b,p),pm(B,a,p),p,-1)
    return not w, (not a and not b)
def tangents(S,lines):
    Sset=set(S); out=[]
    for li,L in enumerate(lines):
        I=[i for i in L if i in Sset]
        if len(I)==1: out.append((I[0],li))
    return out
def info(S,lines):
    Sset=set(S); ld=[len([i for i in L if i in Sset]) for L in lines]
    blocking=min(ld)>=1; cap=max(ld)
    minimal=all(any(ld[li]==1 for li,L in enumerate(lines) if i in L) for i in S)
    return blocking,minimal,cap
