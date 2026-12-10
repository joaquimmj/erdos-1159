"""Elliptic-curve-plus-extras blocking sets in PG(2,p).
Plane: points/lines = normalized vectors in F_p^3; incidence via dot product.
Curves: every smooth plane cubic over F_p (p>3) is, up to PGL(3,p), the image of a
Weierstrass curve E: y^2=x^3+ax+b under the linear system |2O+P|, P in E(F_p);
its projective class depends on (E, P mod 3E(F_p)) [up to Aut(E)].
"""
import itertools, numpy as np

def plane(p):
    pts=[]
    for x in range(p):
        for y in range(p): pts.append((x,y,1))
    for x in range(p): pts.append((x,1,0))
    pts.append((1,0,0))
    P=np.array(pts,dtype=np.int64)
    inc=((P@P.T)%p==0)          # inc[line,point] ; lines indexed like points (dual)
    return P,inc

def norm(v,p):
    v=[int(t)%p for t in v]
    for i in (2,1,0):
        if v[i]:
            inv=pow(v[i],p-2,p); return tuple((t*inv)%p for t in v)
    raise ValueError
def idx(v,p):
    x,y,z=norm(v,p)
    if z: return x*p+y
    if y: return p*p+x
    return p*p+p

# ---------- elliptic curve arithmetic (affine, None = O) ----------
def ec_points(a,b,p):
    sq={}
    for y in range(p): sq.setdefault(y*y%p,[]).append(y)
    pts=[None]
    for x in range(p):
        for y in sq.get((x**3+a*x+b)%p,[]): pts.append((x,y))
    return pts
def ec_add(P,Q,a,p):
    if P is None: return Q
    if Q is None: return P
    if P[0]==Q[0] and (P[1]+Q[1])%p==0: return None
    if P==Q: l=(3*P[0]*P[0]+a)*pow(2*P[1],p-2,p)%p
    else: l=(Q[1]-P[1])*pow(Q[0]-P[0],p-2,p)%p
    x=(l*l-P[0]-Q[0])%p; y=(l*(P[0]-x)-P[1])%p
    return (x,y)
def ec_mul(k,P,a,p):
    R=None
    for _ in range(k): R=ec_add(R,P,a,p)
    return R

def kernel_mod(M,p):
    M=[list(r) for r in M]; n=len(M[0]); piv=[]; r=0
    for c in range(n):
        pr=next((i for i in range(r,len(M)) if M[i][c]%p),None)
        if pr is None: continue
        M[r],M[pr]=M[pr],M[r]; inv=pow(M[r][c],p-2,p)
        M[r]=[(v*inv)%p for v in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]%p:
                f=M[i][c]; M[i]=[(vi-f*vr)%p for vi,vr in zip(M[i],M[r])]
        piv.append(c); r+=1
        if r==len(M): break
    free=[c for c in range(n) if c not in piv]; ker=[]
    for f in free:
        v=[0]*n; v[f]=1
        for i,c in enumerate(piv): v[c]=(-M[i][f])%p
        ker.append(v)
    return ker

MON=[(i,j,3-i-j) for i in range(4) for j in range(4-i)]

def embedded_cubic(a,b,p,Pt,Pplane,):
    """Return boolean mask over plane points of the cubic image of E under |2O+Pt| (Pt != O)."""
    if Pt is None:
        x,y,z=Pplane[:,0],Pplane[:,1],Pplane[:,2]
        return (y*y%p*z-(x**3+a*x*z*z+b*z**3))%p==0
    x0,y0=Pt
    X,Y,Z=Pplane[:,0],Pplane[:,1],Pplane[:,2]
    # image (x : f : 1), f=(y+y0)/(x-x0):  Y^2 X - x0 Y^2 Z - 2 y0 Y Z^2 - X^2 Z - x0 X Z^2 - (x0^2+a) Z^3 = 0
    val=(Y*Y%p*X - x0*Y*Y%p*Z - 2*y0*Y*Z*Z - X*X%p*Z - x0*X*Z*Z - (x0*x0+a)*Z**3)%p
    return val==0

def j_classes(p):
    seen=set(); reps=[]
    for a in range(p):
        for b in range(p):
            if (4*a**3+27*b*b)%p==0 or (a,b) in seen: continue
            orb={((u**4*a)%p,(u**6*b)%p) for u in range(1,p)}
            seen|=orb; reps.append((a,b))
    return reps

def all_cubic_classes(p,Pplane):
    """list of (label, mask) for smooth plane cubics up to (approximately) projective equivalence.
    For each E, the 3E-cosets d of E(F_p) up to sign."""
    out=[]
    for a,b in j_classes(p):
        pts=ec_points(a,b,p); n=len(pts)
        key=lambda Q: Q if Q is not None else (-1,-1)
        triple={key(ec_mul(3,Q,a,p)) for Q in pts}
        cos=[]; done=set()
        for Q in pts:
            if key(Q) in done: continue
            # coset Q+3E
            c={key(ec_add(Q,T if T!=(-1,-1) else None,a,p)) for T in triple}
            negc={key(None if (t==(-1,-1)) else (t[0],(-t[1])%p)) for t in c}
            done|=c|negc
            rep=None if key(Q)==(-1,-1) else Q
            if rep is not None:  # prefer non-2-torsion rep, avoid issues
                pass
            cos.append(rep)
        for d in cos:
            m=embedded_cubic(a,b,p,d,Pplane)
            out.append(((a,b,n,d),m))
    return out
