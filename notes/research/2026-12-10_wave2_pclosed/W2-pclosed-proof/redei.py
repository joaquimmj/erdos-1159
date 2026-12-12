# bivariate polys over F_p as dict {(i,j):c} meaning T^i m^j
from pgp import *
def bmul(A,B,p):
    R={}
    for (i,j),a in A.items():
        for (k,l),b in B.items():
            key=(i+k,j+l); R[key]=(R.get(key,0)+a*b)%p
    return {k:v for k,v in R.items() if v}
def H_of(aff,p):
    H={(0,0):1}
    for (a,b) in aff: H=bmul(H,{(1,0):1,(0,1):a%p,(0,0):(-b)%p},p)
    return H
def divTpT(H,p):
    # divide by T^p - T in T: returns Q,R
    # represent as dict T-degree -> dict m-degree
    from collections import defaultdict
    byT=defaultdict(dict)
    for (i,j),c in H.items(): byT[i][j]=c
    maxT=max(byT) if byT else 0
    Q=defaultdict(dict)
    cur={i:dict(v) for i,v in byT.items()}
    for i in range(maxT,p-1,-1):
        if i in cur and cur[i]:
            coef=cur.pop(i)
            Q[i-p]=coef
            # subtract coef*T^{i-p}*(T^p - T) -> add coef*T^{i-p+1}
            t=i-p+1
            d=cur.setdefault(t,{})
            for j,c in coef.items(): d[j]=(d.get(j,0)+c)%p
            cur[t]={j:c for j,c in d.items() if c}
        else: cur.pop(i,None)
    Qd={(i,j):c for i,v in Q.items() for j,c in v.items() if c}
    Rd={(i,j):c for i,v in cur.items() for j,c in v.items() if c}
    return Qd,Rd
def normalize(S,P,Lines,p,Qi,tl):
    """projective map sending tangent line tl (index) to z=0 and Qi to (0,1,0). returns affine coords of S minus Q"""
    # line coords of tl
    l=P[tl]; q=P[Qi]
    # build matrix M with rows: new x, new y, new z linear forms. z' = l.
    # need forms x',y' with Q -> (0,1,0): x'(Q)=0, z'(Q)=0 (true), y'(Q)!=0
    import itertools
    def dot(u,v): return sum(a*b for a,b in zip(u,v))%p
    for xf in itertools.product(range(p),repeat=3):
        if any(xf) and dot(xf,q)==0:
            # independent from l
            for yf in [(1,0,0),(0,1,0),(0,0,1)]:
                if dot(yf,q)!=0:
                    M=[xf,yf,l]
                    det=(M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))%p
                    if det:
                        aff=[]
                        for i in S:
                            if i==Qi: continue
                            v=P[i]; X=dot(M[0],v);Y=dot(M[1],v);Z=dot(M[2],v)
                            assert Z!=0
                            iz=pow(Z,p-2,p); aff.append((X*iz%p,Y*iz%p))
                        return aff
    raise Exception
