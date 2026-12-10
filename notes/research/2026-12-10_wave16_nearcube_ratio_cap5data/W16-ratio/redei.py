"""Independent re-implementation (W16): Redei vector field of a blocking set of PG(2,p),
eigen-ratios at affine rational singular points, p-closedness test.
Polys in (T,m) as numpy 2D arrays A[i,j] = coeff of T^i m^j (mod p)."""
import numpy as np, itertools, sys

def pts(p):
    P=[]
    for x in range(p):
        for y in range(p): P.append((x,y,1))
    for x in range(p): P.append((x,1,0))
    P.append((1,0,0)); return P

def norm(v,p):
    v=[c%p for c in v]
    for i in (2,1,0):
        if v[i]:
            iv=pow(v[i],p-2,p); return tuple(c*iv%p for c in v)

def lines(p):  # lines are same normalized triples
    return pts(p)

def loads(S,p):
    return {L: sum(1 for P in S if sum(a*b for a,b in zip(L,P))%p==0) for L in lines(p)}

def inv3(M,p):
    import sympy
    Mi=sympy.Matrix(M).inv_mod(p); return [[int(Mi[i,j])%p for j in range(3)] for i in range(3)]

def normalize(S,p):
    """map S so that some Q0 in S -> (0,1,0) and a tangent at Q0 -> z=0. return affine pts."""
    ld=loads(S,p)
    for Q0 in S:
        for L,k in ld.items():
            if k==1 and sum(a*b for a,b in zip(L,Q0))%p==0:
                # R1 on L independent of Q0 ; R3 off L
                R1=next(P for P in pts(p) if P!=Q0 and sum(a*b for a,b in zip(L,P))%p==0)
                R3=next(P for P in pts(p) if sum(a*b for a,b in zip(L,P))%p)
                Minv=[[R1[i],Q0[i],R3[i]] for i in range(3)]
                M=inv3(Minv,p)
                out=[]
                for P in S:
                    if P==Q0: continue
                    w=[sum(M[i][j]*P[j] for j in range(3))%p for i in range(3)]
                    assert w[2]!=0
                    iz=pow(w[2],p-2,p); out.append((w[0]*iz%p,w[1]*iz%p))
                return out
    raise ValueError("no tangent")

def pmul(A,B,p):
    from numpy.polynomial import polynomial as _
    n=A.shape[0]+B.shape[0]-1; m=A.shape[1]+B.shape[1]-1
    C=np.zeros((n,m),dtype=np.int64)
    for (i,j) in zip(*np.nonzero(A)):
        C[i:i+B.shape[0], j:j+B.shape[1]] += A[i,j]*B
        C%=p
    return C

def dT(A,p):
    if A.shape[0]==1: return np.zeros_like(A)
    return (A[1:,:]*np.arange(1,A.shape[0])[:,None])%p
def dm(A,p):
    if A.shape[1]==1: return np.zeros_like(A)
    return (A[:,1:]*np.arange(1,A.shape[1])[None,:])%p
def add(A,B,p):
    n=max(A.shape[0],B.shape[0]); m=max(A.shape[1],B.shape[1])
    C=np.zeros((n,m),dtype=np.int64); C[:A.shape[0],:A.shape[1]]+=A; C[:B.shape[0],:B.shape[1]]+=B
    return C%p
def neg(A,p): return (-A)%p
def iszero(A): return not np.any(A)
def ev(A,T,m,p):
    s=0
    for (i,j) in zip(*np.nonzero(A)): s+=int(A[i,j])*pow(T,int(i),p)*pow(m,int(j),p)
    return s%p

def redei(aff,p):
    H=np.ones((1,1),dtype=np.int64)
    for (a,b) in aff:
        l=np.zeros((2,2),dtype=np.int64); l[1,0]=1; l[0,1]=a%p; l[0,0]=(-b)%p
        H=pmul(H,l,p)
    n=H.shape[0]; G=np.zeros((n,n),dtype=np.int64); K=np.zeros((n,n),dtype=np.int64)
    R=H.copy()
    changed=True
    while changed:
        changed=False
        for i in range(R.shape[0]-1,p-1,-1):
            for j in range(R.shape[1]):
                c=R[i,j]
                if c:
                    G[i-p,j]=(G[i-p,j]+c)%p; R[i,j]=0; R[i-p+1,j]=(R[i-p+1,j]+c)%p; changed=True
        for j in range(R.shape[1]-1,p-1,-1):
            for i in range(R.shape[0]):
                c=R[i,j]
                if c:
                    K[i,j-p]=(K[i,j-p]+c)%p; R[i,j]=0; R[i,j-p+1]=(R[i,j-p+1]+c)%p; changed=True
    assert iszero(R), "remainder nonzero"
    return G,K

def deg(A):
    nz=list(zip(*np.nonzero(A)))
    return max(i+j for i,j in nz) if nz else -1

def apply(vT,vm,f,p):  # v(f) = vT f_T + vm f_m
    return add(pmul(vT,dT(f,p),p), pmul(vm,dm(f,p),p),p)

def ppower(vT,vm,p):
    T=np.zeros((2,1),dtype=np.int64); T[1,0]=1
    m=np.zeros((1,2),dtype=np.int64); m[0,1]=1
    a,b=T,m
    for _ in range(p): a=apply(vT,vm,a,p); b=apply(vT,vm,b,p)
    return a,b

def trim(A):
    nz=np.nonzero(A)
    if len(nz[0])==0: return np.zeros((1,1),dtype=np.int64)
    return A[:nz[0].max()+1,:nz[1].max()+1]
