import random, sys
from geom import *
def inv(a,p): return pow(a%p,p-2,p)
def norm(v,p):
    for i in range(3):
        if v[i]%p:
            c=inv(v[i],p); return tuple((t*c)%p for t in v)
def solve3(M,v,p):
    # solve M a = v, M 3x3 columns given as list of column vectors
    import itertools
    A=[[M[j][i]%p for j in range(3)]+[v[i]%p] for i in range(3)]
    for c in range(3):
        r=next(r for r in range(c,3) if A[r][c])
        A[c],A[r]=A[r],A[c]
        iv=inv(A[c][c],p); A[c]=[x*iv%p for x in A[c]]
        for r in range(3):
            if r!=c and A[r][c]:
                f=A[r][c]; A[r]=[(x-f*y)%p for x,y in zip(A[r],A[c])]
    return [A[i][3] for i in range(3)]
def combo(S,P,L,p,C):
    """for each line linf with w>=1: return list of (w,e,LHS,RHS)"""
    on=[[] for _ in P]
    for li,l in enumerate(L):
        for x in l: on[x].append(li)
    load=[sum(1 for x in l if x in S) for l in L]
    s=len(S); out=[]
    for li,l in enumerate(L):
        w=load[li]
        if w<1: continue
        e=s-w-p
        lhs=0
        for R in l:
            if R in S: continue
            lhs+=sum(max(load[lj]-2,0) for lj in on[R] if lj!=li)
        out.append((li,w,e,lhs,e*(e-1)))
    return out
def algebra(S,P,L,p,li):
    import sympy as sp
    X,Y=sp.symbols('X Y')
    l=L[li]; Sl=[x for x in l if x in S]
    Pinf=P[Sl[0]]; Q=P[[x for x in l if x!=Sl[0]][0]]
    O=P[next(i for i in range(len(P)) if i not in l)]
    M=[Q,Pinf,O]
    A=[]
    for x in S:
        a=solve3(M,P[x],p)
        if a[2]==0: continue
        c=inv(a[2],p); A.append(((a[0]*c)%p,(a[1]*c)%p))
    R=sp.Poly(1,X,Y,modulus=p)
    for (a,b) in A: R=R*sp.Poly(X-b+a*Y,X,Y,modulus=p)
    # quotient by X^p-X in F_p[Y][X]
    Rx=sp.Poly(R.as_expr(),X,domain=sp.GF(p)[Y]) if False else None
    Gq,rem=sp.div(R,sp.Poly(X**p-X,X,Y,modulus=p),X,Y)
    e=len(A)-p
    G=Gq
    Gx=sp.Poly(G.as_expr(),X)  # coefficients in Y
    D=sp.Poly(sp.discriminant(G.as_expr(),X),Y,modulus=p)
    return e,G.total_degree(),D
if __name__=="__main__":
    p=int(sys.argv[1]); C=int(sys.argv[2]); n=int(sys.argv[3])
    rnd=random.Random(1)
    P,L=lines_of(p)
    on=[[] for _ in P]
    for li,l in enumerate(L):
        for x in l: on[x].append(li)
    seen=0; viol=0; cnt=0; hist={}
    for t in range(n):
        tgt=rnd.randint(2*p-2,2*p+4) if C==4 else rnd.randint(int(1.5*p),3*p)
        S,_,_=search(p,C,tries=20000,seed=rnd.randint(0,10**9),target=tgt)
        if S is None: continue
        S=minimalize(S,L,on,rnd); s=len(S)
        for (li,w,e,lhs,rhs) in combo(S,P,L,p,C):
            if s<3*p+3-2*w and e>=0:
                cnt+=1; k=(e>=p-1)
                hist[k]=hist.get(k,0)+1
                if lhs>rhs: viol+=1; print("VIOL",s,w,e,lhs,rhs)
        seen+=1
    print("sets",seen,"checks",cnt,"e>=p-1 checks",hist.get(True,0),"violations",viol)
