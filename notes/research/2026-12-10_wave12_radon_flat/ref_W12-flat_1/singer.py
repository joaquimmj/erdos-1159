"""Singer perfect difference sets for PG(2,p), p prime, and FFT line loads.
Points of PG(2,p) = F_{p^3}^*/F_p^* = <g> mod N. Line D = {i : coeff_x2(g^i) = 0}.
Lines = translates D + t. Load of line D+t on S is |S cap (D+t)|.
"""
import numpy as np, sys, functools

def factor(n):
    f=[];d=2
    while d*d<=n:
        while n%d==0: f.append(d); n//=d
        d+=1
    if n>1: f.append(n)
    return sorted(set(f))

def mulmod(a,b,f,p):
    # a,b: lists of 3 coeffs (c0,c1,c2); f monic cubic x^3 = -(f0 + f1 x + f2 x^2)
    c=[0]*5
    for i in range(3):
        if a[i]:
            for j in range(3): c[i+j]+=a[i]*b[j]
    for k in (4,3):
        if c[k]:
            v=c[k]; c[k]=0
            c[k-3]-=v*f[0]; c[k-2]-=v*f[1]; c[k-1]-=v*f[2]
    return [c[0]%p,c[1]%p,c[2]%p]

def powmod(a,e,f,p):
    r=[1,0,0]
    while e:
        if e&1: r=mulmod(r,a,f,p)
        a=mulmod(a,a,f,p); e>>=1
    return r

def irreducible_cubic(p):
    for f2 in range(p):
        for f1 in range(p):
            for f0 in range(1,p):
                # no roots
                if all((x*x*x+f2*x*x+f1*x+f0)%p for x in range(p)):
                    yield [f0,f1,f2]

@functools.lru_cache(None)
def singer(p):
    N=p*p+p+1
    fac=factor(N)
    for f in irreducible_cubic(p):
        g=[0,1,0]  # x
        ok=True
        for r in fac:
            h=powmod(g,N//r,f,p)
            if h[1]==0 and h[2]==0: ok=False;break
        if ok: break
    # enumerate g^i
    D=[]
    a=[1,0,0]
    for i in range(N):
        if a[2]==0: D.append(i)
        a=mulmod(a,g,f,p)
    D=np.array(D,dtype=np.int64)
    assert len(D)==p+1, (p,len(D))
    return D

def check_pds(D,N):
    diffs=((D[:,None]-D[None,:])%N).ravel()
    c=np.bincount(diffs,minlength=N)
    return c[0]==len(D) and np.all(c[1:]==1)

class Plane:
    def __init__(self,p):
        self.p=p; self.N=p*p+p+1
        self.D=singer(p)
        d=np.zeros(self.N); d[self.D]=1
        self.Dhat=np.fft.rfft(d)
    def loads(self,x):
        """load of line D+t = sum_{d in D} x[d+t] = (x corr 1_D)(t)"""
        X=np.fft.rfft(x)
        return np.fft.irfft(X*np.conj(self.Dhat),n=self.N)
    def pencil(self,y):
        """for line-function y(t), pencil sum at point u = sum_{t: u in D+t} y(t) = sum_d y(u-d)"""
        Y=np.fft.rfft(y)
        return np.fft.irfft(Y*self.Dhat,n=self.N)
    def int_loads(self,S):
        x=np.zeros(self.N); x[S]=1
        return np.rint(self.loads(x)).astype(int)

if __name__=="__main__":
    for p in [2,3,5,7,11,13,17,19,23,29,31]:
        D=singer(p); N=p*p+p+1
        print(p,N,check_pds(D,N))
