# Independent combinatorial model of Kestenband arcs in PG(2,q^2).
# Points of PG(2,q^2) = Z_N (N=q^4+q^2+1) via omega^k, omega primitive in F_{q^6}.
# Kestenband arc A_P (P in Z_n', n'=q^2+q+1) = {k : k = P mod n'}  (norm map omega^k -> beta^k, beta=omega^{q^3+1}).
# Line l_0 of PG(2,q^2) = D = {k : Tr_{q^6/q^2}(omega^k)=0}; lines = D - s.
# PG(2,q) lines: D' + a, D' = {i : Tr_{q^3/q}(beta^i)=0}.
import sys, random
from sympy import factorint, isprime
import numpy as np

def prime_power(q):
    f = factorint(q); assert len(f)==1; (p,e), = f.items(); return p,e

def polymulmod(a,b,f,p):
    d=len(f)-1
    r=[0]*(2*d-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y: r[i+j]=(r[i+j]+x*y)%p
    # f monic, f[d]=1, coefficients low->high
    for k in range(2*d-2,d-1,-1):
        c=r[k]
        if c:
            r[k]=0
            for j in range(d):
                r[k-d+j]=(r[k-d+j]-c*f[j])%p
    return r[:d]

def polypow(a,n,f,p):
    d=len(f)-1; res=[1]+[0]*(d-1); b=a[:]
    while n:
        if n&1: res=polymulmod(res,b,f,p)
        b=polymulmod(b,b,f,p); n>>=1
    return res

def primitive_poly(p,d,seed=1):
    rng=random.Random(seed); M=p**d-1; pf=list(factorint(M).keys())
    x=[0,1]+[0]*(d-2)
    while True:
        f=[rng.randrange(p) for _ in range(d)]+[1]
        if f[0]==0: continue
        one=[1]+[0]*(d-1)
        if polypow(x,M,f,p)!=one: continue
        if all(polypow(x,M//r,f,p)!=one for r in pf): return f

def frob_matrix(f,p):
    d=len(f)-1; F=np.zeros((d,d),dtype=np.int64)
    for j in range(d):
        e=[0]*d; e[j]=1
        F[:,j]=polypow(e,p,f,p)
    return F

def matpow(A,n,p):
    d=A.shape[0]; R=np.eye(d,dtype=np.int64); B=A.copy()
    while n:
        if n&1: R=(R@B)%p
        B=(B@B)%p; n>>=1
    return R

def build(q,seed=1):
    p,e=prime_power(q); d=6*e
    f=primitive_poly(p,d,seed)
    Fr=frob_matrix(f,p)
    Fq=matpow(Fr,e,p)
    N=q**4+q**2+1; n1=q*q+q+1
    T6=(np.eye(d,dtype=np.int64)+matpow(Fq,2,p)+matpow(Fq,4,p))%p   # Tr_{q^6/q^2}
    T3=(np.eye(d,dtype=np.int64)+Fq+matpow(Fq,2,p))%p               # Tr_{q^3/q} (on F_{q^3})
    # enumerate omega^k, k<N
    x=[0,1]+[0]*(d-2); cur=[1]+[0]*(d-1)
    V=np.zeros((N,d),dtype=np.int64)
    for k in range(N):
        V[k]=cur; cur=polymulmod(cur,x,f,p)
    D=np.nonzero(((V@T6.T)%p).any(axis=1)==False)[0]
    beta=polypow(x,q**3+1,f,p); cur=[1]+[0]*(d-1); W=np.zeros((n1,d),dtype=np.int64)
    for i in range(n1):
        W[i]=cur; cur=polymulmod(cur,beta,f,p)
    Dp=np.nonzero(((W@T3.T)%p).any(axis=1)==False)[0]
    assert len(D)==q*q+1, (len(D),q)
    assert len(Dp)==q+1
    return dict(q=q,N=N,n1=n1,D=D,Dp=Dp)

def plane_q(M):
    """incidence of PG(2,q): lines a -> set (Dp+a) mod n1"""
    n1=M['n1']; Dp=M['Dp']
    inc=np.zeros((n1,n1),dtype=np.int8)  # inc[a,P]
    for a in range(n1): inc[a,(Dp+a)%n1]=1
    return inc

def hist(M):
    return np.bincount(M['D']%M['n1'],minlength=M['n1'])
