# Independent reviewer code: own GF(q), own PG(2,q) lines, exact elimination mod l.
import itertools, numpy as np, sys, json
class GF:
    def __init__(s,p,h=1):
        s.p,s.h,s.q=p,h,p**h
        if h==1:
            s.mul=lambda a,b:(a*b)%p; s.add=lambda a,b:(a+b)%p; s.neg=lambda a:(-a)%p
            return
        # find irreducible monic poly of degree h by brute force
        for coeffs in itertools.product(range(p),repeat=h):
            f=list(coeffs)+[1]  # low..high
            if all(sum(f[i]*pow(x,i,p) for i in range(h+1))%p for x in range(p)):
                if h<=3: break
        s.f=f
        els=[tuple(reversed(t)) for t in itertools.product(range(p),repeat=h)]
        s.idx={e:i for i,e in enumerate(els)}; s.els=els
        q=s.q
        A=np.zeros((q,q),int);M=np.zeros((q,q),int)
        for i,a in enumerate(els):
            for j,b in enumerate(els):
                A[i,j]=s.idx[tuple((x+y)%p for x,y in zip(a,b))]
                prod=[0]*(2*h-1)
                for u in range(h):
                    for v in range(h): prod[u+v]=(prod[u+v]+a[u]*b[v])%p
                for d in range(2*h-2,h-1,-1):
                    c=prod[d]
                    if c:
                        for k in range(h+1): prod[d-h+k]=(prod[d-h+k]-c*f[k])%p
                M[i,j]=s.idx[tuple(prod[:h])]
        s.A,s.M=A,M
        s.mul=lambda a,b:int(M[a,b]); s.add=lambda a,b:int(A[a,b])
        z=s.idx[tuple([0]*h)]; assert z==0
        s.neg=lambda a:[j for j in range(q) if A[a,j]==0][0]
    def pw(s,a,e):
        r=1
        for _ in range(e): r=s.mul(r,a)
        return r
def points(F):
    q=F.q; P=[(1,y,z) for y in range(q) for z in range(q)]+[(0,1,z) for z in range(q)]+[(0,0,1)]
    return P
def onl(F,L,P): return F.add(F.add(F.mul(L[0],P[0]),F.mul(L[1],P[1])),F.mul(L[2],P[2]))==0
def normalize(F,v):
    # scale so first nonzero = 1
    for c in v:
        if c:
            inv=[x for x in range(F.q) if F.mul(c,x)==1][0]
            return tuple(F.mul(inv,x) for x in v)
def rich(F,S,k=3):
    rows=[]
    for L in points(F):
        r=[i for i,P in enumerate(S) if onl(F,L,P)]
        if len(r)>=k: rows.append(r)
    return rows
def loads(F,S):
    return [sum(onl(F,L,P) for P in S) for L in points(F)]
def rank_mod(A,l):
    A=np.array(A,dtype=np.int64)%l; r=0; m,n=A.shape
    for c in range(n):
        piv=None
        for i in range(r,m):
            if A[i,c]: piv=i;break
        if piv is None: continue
        A[[r,piv]]=A[[piv,r]]
        A[r]=(A[r]*pow(int(A[r,c]),l-2,l))%l
        col=A[:,c].copy(); col[r]=0; nz=np.nonzero(col)[0]
        A[nz]=(A[nz]-np.outer(col[nz],A[r]))%l
        r+=1
        if r==m: break
    return r
def mat(rows,n):
    M=np.zeros((len(rows),n),dtype=np.int64)
    for i,r in enumerate(rows): M[i,r]=1
    return M
