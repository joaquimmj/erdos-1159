# core tools: PG(2,p), Redei field (G,K), line restrictions
import itertools, json, flint
from collections import defaultdict, Counter
def points(p):
    P=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    return P
def build(p):
    P=points(p)
    Lines=[[i for i,pt in enumerate(P) if (l[0]*pt[0]+l[1]*pt[1]+l[2]*pt[2])%p==0] for l in P]
    return P,Lines
def loads(S,Lines):
    s=set(S); return [sum(1 for i in L if i in s) for L in Lines]
def dot(u,v,p): return sum(a*b for a,b in zip(u,v))%p
def det3(M,p):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))%p
def affine(S,p,P,Lines,Qi=None):
    """choose Q0 in S on a tangent line; map tangent line to z=0, Q0 to (0,1,0).
    returns list of affine coords (a,b) of S minus Q0"""
    ld=loads(S,Lines)
    cands=[Qi] if Qi is not None else S
    for Q in cands:
        tls=[li for li,L in enumerate(Lines) if ld[li]==1 and Q in L]
        if tls: break
    l=P[tls[0]]; q=P[Q]
    for xf in itertools.product(range(p),repeat=3):
        if any(xf) and dot(xf,q,p)==0:
            for yf in [(1,0,0),(0,1,0),(0,0,1)]:
                if dot(yf,q,p):
                    M=[xf,yf,l]
                    if det3(M,p):
                        aff=[]
                        for i in S:
                            if i==Q: continue
                            v=P[i]; X=dot(M[0],v,p);Y=dot(M[1],v,p);Z=dot(M[2],v,p)
                            iz=pow(Z,p-2,p); aff.append((X*iz%p,Y*iz%p))
                        return aff
def bmul(A,B,p):
    R=defaultdict(int)
    for (i,j),a in A.items():
        for (k,l),b in B.items(): R[(i+k,j+l)]=(R[(i+k,j+l)]+a*b)%p
    return {k:v for k,v in R.items() if v}
def H_of(aff,p):
    H={(0,0):1}
    for (a,b) in aff: H=bmul(H,{(1,0):1,(0,1):a%p,(0,0):(-b)%p},p)
    return H
def redei(aff,p):
    """H = G (T^p-T) + K (m^p-m), deg G,K <= d. reduce: monomials T^i m^j, i>=p -> G part"""
    H=H_of(aff,p)
    # reduce iteratively: T^i m^j with i>=p: T^i = T^{i-p}(T^p-T)+T^{i-p+1}
    G=defaultdict(int); K=defaultdict(int); cur=dict(H)
    while True:
        big=[k for k,c in cur.items() if c and (k[0]>=p or k[1]>=p)]
        if not big: break
        k=max(big,key=lambda x:(x[0]+x[1],x)); c=cur.pop(k)
        i,j=k
        if i>=p:
            G[(i-p,j)]=(G[(i-p,j)]+c)%p; kk=(i-p+1,j)
        else:
            K[(i,j-p)]=(K[(i,j-p)]+c)%p; kk=(i,j-p+1)
        cur[kk]=(cur.get(kk,0)+c)%p
    assert all(c%p==0 for c in cur.values())
    G={k:v for k,v in G.items() if v}; K={k:v for k,v in K.items() if v}
    return G,K
def ev(Pd,T,m,p): return sum(c*pow(T,i,p)*pow(m,j,p) for (i,j),c in Pd.items())%p
def dT(Pd,p): return {(i-1,j):c*i%p for (i,j),c in Pd.items() if i and c*i%p}
def dm(Pd,p): return {(i,j-1):c*j%p for (i,j),c in Pd.items() if j and c*j%p}
def F_P(aff,P0,p):
    a0,b0=P0
    F=flint.nmod_poly([1],p)
    for (a,b) in aff:
        if (a,b)==P0: continue
        F*=flint.nmod_poly([(b0-b)%p,(a-a0)%p],p)
    return F
def tpt(p): return flint.nmod_poly([0,p-1]+[0]*(p-2)+[1],p)
