# General GF(q) engine: Redei-normalised foliation of a blocking set, p-closedness, cofactors.
import numpy as np, itertools, sys
from collections import Counter

def factor_q(q):
    for p in range(2,q+1):
        if q%p==0:
            h=0; r=q
            while r%p==0: r//=p; h+=1
            assert r==1; return p,h

class Field:
    def __init__(self,q):
        self.q=q; p,h=factor_q(q); self.p=p; self.h=h
        if h==1:
            self.prime=True
            self.ADD=(np.arange(q)[:,None]+np.arange(q)[None,:])%q
            self.MUL=(np.arange(q)[:,None]*np.arange(q)[None,:])%q
        else:
            self.prime=False
            # find monic irreducible of degree h: coefficients c0..c_{h-1}
            def digits(x): return [(x//p**i)%p for i in range(h)]
            def fromd(d): return sum(int(c)*p**i for i,c in enumerate(d))
            for cs in itertools.product(range(p),repeat=h):
                if cs[0]==0: continue
                # irreducible check: no roots and (for h=4) no quadratic factor -> brute force by generating multiplicative group order q-1 of x (primitive) 
                def mulx(d):
                    top=d[-1]; nd=[0]+d[:-1]
                    return [(nd[i]-top*cs[i])%p for i in range(h)]
                # check x is primitive: order q-1
                d=[1]+[0]*(h-1); seen=set()
                ok=True
                for k in range(1,q):
                    d=mulx(d)
                    if d==[1]+[0]*(h-1):
                        ok=(k==q-1); break
                else: ok=False
                if ok: break
            # exp/log tables
            exp=[0]*(2*q); log=[0]*q
            d=[1]+[0]*(h-1)
            for k in range(q-1):
                v=fromd(d); exp[k]=v; log[v]=k; d=mulx(d)
            for k in range(q-1,2*q): exp[k]=exp[k-(q-1)]
            self.ADD=np.zeros((q,q),dtype=np.int64)
            for a in range(q):
                for b in range(q):
                    self.ADD[a,b]=fromd([(x+y)%p for x,y in zip(digits(a),digits(b))])
            self.MUL=np.zeros((q,q),dtype=np.int64)
            for a in range(1,q):
                for b in range(1,q):
                    self.MUL[a,b]=exp[log[a]+log[b]]
        self.NEG=np.array([int(np.where(self.ADD[a]==0)[0][0]) for a in range(q)])
        self.INV=np.zeros(q,dtype=np.int64)
        for a in range(1,q): self.INV[a]=int(np.where(self.MUL[a]==1)[0][0])
        # integer k times element
        self.INT=np.zeros((p,q),dtype=np.int64)
        for k in range(1,p): self.INT[k]=self.ADD[self.INT[k-1],np.arange(q)]
        self.one=1
    def add(self,a,b): return self.ADD[a,b] if not self.prime else (a+b)%self.q
    def sub(self,a,b): return self.add(a,self.NEG[b])
    def mul(self,a,b): return self.MUL[a,b] if not self.prime else (a*b)%self.q
    def frob(self,a): # a^p
        r=1
        for _ in range(self.p): r=self.MUL[r,a]
        return r
    def in_prime(self,a): return self.frob(a)==a

def pg(F):
    q=F.q
    pts=[(x,y,1) for x in range(q) for y in range(q)]+[(x,1,0) for x in range(q)]+[(1,0,0)]
    idx={p:i for i,p in enumerate(pts)}
    P=np.array(pts)
    lines=[]
    for l in pts:
        v=F.add(F.add(F.MUL[l[0],P[:,0]],F.MUL[l[1],P[:,1]]),F.MUL[l[2],P[:,2]])
        lines.append([int(x) for x in np.nonzero(v==0)[0]])
    return pts,idx,lines

def normalize_pt(F,v):
    v=list(v)
    for i in (2,1,0):
        if v[i]%F.q!=0 or (F.prime and v[i]%F.q):
            if v[i]!=0:
                inv=F.INV[v[i]]; return tuple(int(F.MUL[inv,x]) for x in v)
    raise ValueError

def dot(F,u,v):
    r=0
    for a,b in zip(u,v): r=F.ADD[r,F.MUL[a,b]]
    return int(r)

def det3(F,M):
    def m(a,b): return int(F.MUL[a,b])
    def s(a,b): return int(F.ADD[a,F.NEG[b]])
    def ad(a,b): return int(F.ADD[a,b])
    t1=m(M[0][0],s(m(M[1][1],M[2][2]),m(M[1][2],M[2][1])))
    t2=m(M[0][1],s(m(M[1][0],M[2][2]),m(M[1][2],M[2][0])))
    t3=m(M[0][2],s(m(M[1][0],M[2][1]),m(M[1][1],M[2][0])))
    return ad(s(t1,t2),t3)

def loads(S,lines):
    s=set(S); return [sum(1 for i in L if i in s) for L in lines]

def affine_redei(F,S,pts,lines,ld,Qi=None,tl=None):
    if Qi is None:
        for Qi in S:
            tls=[li for li,L in enumerate(lines) if ld[li]==1 and Qi in L]
            if tls: tl=tls[0]; break
        else: return None
    l=pts[tl]; qv=pts[Qi]; q=F.q
    for xf in itertools.product(range(q),repeat=3):
        if any(xf) and dot(F,xf,qv)==0:
            for yf in [(1,0,0),(0,1,0),(0,0,1)]:
                if dot(F,yf,qv)!=0:
                    M=[xf,yf,l]
                    if det3(F,M):
                        aff=[]
                        for i in S:
                            if i==Qi: continue
                            v=pts[i]; X=dot(F,M[0],v);Y=dot(F,M[1],v);Z=dot(F,M[2],v)
                            assert Z!=0
                            iz=F.INV[Z]; aff.append((int(F.MUL[X,iz]),int(F.MUL[Y,iz])))
                        return aff
    raise Exception

# dense bivariate polys: array [i,j] coefficient of T^i m^j
def pmul(F,A,B,D):
    R=np.zeros((D,D),dtype=np.int64)
    ia,ja=np.nonzero(A)
    nb=min(B.shape[0],D); mb=min(B.shape[1],D)
    for i,j in zip(ia,ja):
        if i>=D or j>=D: continue
        hi=min(nb,D-i); hj=min(mb,D-j)
        c=A[i,j]
        if F.prime:
            R[i:i+hi,j:j+hj]=(R[i:i+hi,j:j+hj]+c*B[:hi,:hj])%F.q
        else:
            R[i:i+hi,j:j+hj]=F.ADD[R[i:i+hi,j:j+hj],F.MUL[c,B[:hi,:hj]]]
    return R
def padd(F,A,B): return F.add(A,B)
def pneg(F,A): return F.NEG[A]
def dT(F,A):
    B=np.zeros_like(A); k=np.arange(1,A.shape[0])%F.p
    B[:-1,:]=F.INT[k[:,None],A[1:,:]]; return B
def dm(F,A):
    B=np.zeros_like(A); k=np.arange(1,A.shape[1])%F.p
    B[:,:-1]=F.INT[k[None,:],A[:,1:]]; return B
def pad(A,D):
    R=np.zeros((D,D),dtype=np.int64); a=min(A.shape[0],D); b=min(A.shape[1],D); R[:a,:b]=A[:a,:b]; return R

def H_of(F,aff,D):
    H=np.zeros((D,D),dtype=np.int64); H[0,0]=1
    for (a,b) in aff:
        L=np.zeros((2,2),dtype=np.int64); L[1,0]=1; L[0,1]=a; L[0,0]=F.NEG[b]
        H=pmul(F,H,L,D)
    return H

def decompose(F,H):
    # H = G (T^q - T) + K (m^q - m); returns G,K
    q=F.q; D=H.shape[0]
    R=H.copy(); G=np.zeros_like(H)
    for i in range(D-1,q-1,-1):
        row=R[i].copy()
        if row.any():
            G[i-q]=F.add(G[i-q],row); R[i]=0; R[i-q+1]=F.add(R[i-q+1],row)
    K=np.zeros_like(H)
    for j in range(D-1,q-1,-1):
        col=R[:,j].copy()
        if col.any():
            K[:,j-q]=F.add(K[:,j-q],col); R[:,j]=0; R[:,j-q+1]=F.add(R[:,j-q+1],col)
    assert not R.any(), "not blocking?"
    return G,K

def degree(A):
    nz=np.nonzero(A); return int(max(nz[0]+nz[1])) if len(nz[0]) else -1

def setup(F,S,pts,lines,ld=None):
    if ld is None: ld=loads(S,lines)
    aff=affine_redei(F,S,pts,lines,ld)
    s=len(S); D0=s+1
    H=H_of(F,aff,D0)
    G,K=decompose(F,H)
    d=max(degree(G),degree(K))
    vT=pneg(F,K); vm=G
    return aff,vT[:d+1,:d+1].copy(),vm[:d+1,:d+1].copy(),d

def pcurv(F,vT,vm,d):
    p=F.p; D=p*max(d-1,0)+d+3
    VT=pad(vT,D); VM=pad(vm,D)
    def ap(X): return F.add(pmul(F,vT,dT(F,X),D),pmul(F,vm,dm(F,X),D))
    a=np.zeros((D,D),dtype=np.int64); a[1,0]=1
    b=np.zeros((D,D),dtype=np.int64); b[0,1]=1
    for _ in range(p): a=ap(a); b=ap(b)
    w=F.sub(pmul(F,vT,b,D),pmul(F,vm,a,D))
    return a,b,w

# polynomial division of P(T,m) by (T + a m - b): i.e. T - r(m), r = b - a m
def div_line(F,P,a,b):
    D=P.shape[0]
    n=D-1
    Q=np.zeros_like(P)
    # rows indexed by T-degree
    cur=np.zeros(P.shape[1],dtype=np.int64)
    r0=b; r1=F.NEG[a]
    def mulr(v):
        out=F.mul(r0,v).copy() if True else None
        out=np.array(out)
        sh=np.zeros_like(v); sh[1:]=F.mul(r1,v[:-1]) if len(v)>1 else 0
        return F.add(out,sh)
    for k in range(n,0,-1):
        cur=F.add(P[k],mulr(cur)) if k<n else P[k].copy()
        Q[k-1]=cur
    rem=F.add(P[0],mulr(cur))
    return Q,rem

def rank_nullspace(F,M):
    # M: rows x cols list of lists (field ints); returns rank, nullspace basis (cols)
    M=[list(map(int,r)) for r in M]; R=len(M); C=len(M[0]) if R else 0
    piv=[]; r=0
    for c in range(C):
        pr=next((i for i in range(r,R) if M[i][c]),None)
        if pr is None: continue
        M[r],M[pr]=M[pr],M[r]; inv=int(F.INV[M[r][c]])
        M[r]=[int(F.MUL[inv,x]) for x in M[r]]
        for i in range(R):
            if i!=r and M[i][c]:
                f=M[i][c]; M[i]=[int(F.ADD[x,F.NEG[F.MUL[f,y]]]) for x,y in zip(M[i],M[r])]
        piv.append(c); r+=1
        if r==R: break
    free=[c for c in range(C) if c not in piv]
    basis=[]
    for fc in free:
        v=[0]*C; v[fc]=1
        for i,pc in enumerate(piv): v[pc]=int(F.NEG[M[i][fc]])
        basis.append(v)
    return r,basis

def read_set(fn,F,idx):
    S=[]
    for line in open(fn):
        line=line.split('#')[0].split()
        if len(line)==3:
            S.append(idx[normalize_pt(F,[int(x) for x in line])])
    return sorted(set(S))
