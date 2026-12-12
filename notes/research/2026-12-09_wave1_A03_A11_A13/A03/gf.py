# GF(p^k) elements as tuples of length k (coeffs low->high) ; polynomials over GF as lists of elements
import random
def find_irred(p,k):
    import itertools
    while True:
        f=[random.randrange(p) for _ in range(k)]+[1]
        # check no roots and irreducible by brute: test gcd with x^{p^i}-x for i<=k/2
        if is_irred(f,p): return f
def pmod(a,f,p):
    a=a[:]
    while len(a)>=len(f):
        c=a[-1]
        if c:
            sh=len(a)-len(f)
            for i in range(len(f)): a[sh+i]=(a[sh+i]-c*f[i])%p
        a.pop()
    return a
def pmul(a,b,p):
    if not a or not b: return []
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    return r
def ptrim(a):
    while a and a[-1]==0: a.pop()
    return a
def pgcd(a,b,p):
    a=ptrim(a[:]); b=ptrim(b[:])
    while b:
        a,b=b,ptrim(pmod(a,b,p)); 
    return a
def ppowmod(a,e,f,p):
    r=[1]; a=pmod(a,f,p)
    while e:
        if e&1: r=pmod(pmul(r,a,p),f,p)
        a=pmod(pmul(a,a,p),f,p); e>>=1
    return r
def is_irred(f,p):
    k=len(f)-1; x=[0,1]
    xp=x
    for i in range(1,k//2+1):
        xp=ppowmod(xp,p,f,p)
        d=ptrim([ (xp[j] if j<len(xp) else 0)-(x[j] if j<len(x) else 0) for j in range(max(len(xp),2))])
        d=[c%p for c in d]; d=ptrim(d)
        g=pgcd(f,d,p)
        if len(g)>1: return False
    return True
class GF:
    def __init__(s,p,k):
        s.p=p;s.k=k;s.f=find_irred(p,k) if k>1 else [0,1]
    def norm(s,a):
        a=pmod(list(a),s.f,s.p) if s.k>1 else [a[0]%s.p]
        return tuple(a+[0]*(s.k-len(a)))
    def add(s,a,b): return tuple((x+y)%s.p for x,y in zip(a,b))
    def sub(s,a,b): return tuple((x-y)%s.p for x,y in zip(a,b))
    def mul(s,a,b): return s.norm(pmul(list(a),list(b),s.p)) if s.k>1 else ((a[0]*b[0])%s.p,)
    def zero(s): return (0,)*s.k
    def one(s): return (1,)+(0,)*(s.k-1)
    def const(s,c): return ((c%s.p),)+(0,)*(s.k-1)
    def iszero(s,a): return not any(a)
    def inv(s,a):
        return s.pow(a,s.p**s.k-2)
    def pow(s,a,e):
        r=s.one()
        while e:
            if e&1: r=s.mul(r,a)
            a=s.mul(a,a); e>>=1
        return r
    def rand(s): return tuple(random.randrange(s.p) for _ in range(s.k))
# polys over GF: list of elements low->high
def Ptrim(F,a):
    while a and F.iszero(a[-1]): a.pop()
    return a
def Pmod(F,a,b):
    a=a[:]; b=Ptrim(F,b[:]); ib=F.inv(b[-1])
    while len(a)>=len(b):
        c=F.mul(a[-1],ib); sh=len(a)-len(b)
        for i in range(len(b)): a[sh+i]=F.sub(a[sh+i],F.mul(c,b[i]))
        a.pop(); Ptrim(F,a)
    return Ptrim(F,a)
def Pgcd(F,a,b):
    a=Ptrim(F,a[:]); b=Ptrim(F,b[:])
    while b: a,b=b,Pmod(F,a,b)
    return a
def Pderiv(F,a):
    return Ptrim(F,[F.mul(F.const(i),a[i]) for i in range(1,len(a))])
