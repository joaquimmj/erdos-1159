# Constructive check of the Band Lemma: finds a window, Dirichlet direction (s,r), and a line with >= n_G/D points.
import numpy as np
from fractions import Fraction
def dirichlet(sig,Q):
    best=None
    for s in range(1,Q+1):
        r=round(s*sig)
        if abs(s*sig-r)<1/Q: return s,r
    raise Exception
def check(p,f,fp,P,C,V,W,Q):
    n=len(P); tau=2*C*W*V/n
    J=-(-p//W); wins=[[] for _ in range(J)]
    for (x,y) in P: wins[x//W].append((x,y))
    good=[]
    for j in range(J):
        xs=np.linspace(j*W,min(j*W+W-1,p-1),200); d=fp(xs); var=np.abs(np.diff(d)).sum()
        if var<=tau: good.append(j)
    jb=max(good,key=lambda j:len(wins[j])); nG=len(wins[jb])
    assert nG>=n*W/(4*p)-1e-9, (nG,n*W/(4*p))
    pts=wins[jb]; u=min(x for x,_ in pts); sig=fp(u)
    s,r=dirichlet(sig,Q)
    vals=[s*y-r*x for x,y in pts]; D=2*W/Q+2*Q*tau*W+Q*C+1
    assert max(vals)-min(vals)<=D, (max(vals)-min(vals),D)
    c=max(set(vals),key=vals.count); line=[(x,y) for (x,y),v in zip(pts,vals) if v==c]
    # verify collinear mod p: all on s*y - r*x = c mod p
    assert all((s*y-r*x-c)%p==0 for x,y in line)
    return len(line), nG/D, (s,r)
rng=np.random.default_rng(5)
for p in [101,401,1009,4001]:
    a=rng.uniform(0.2,1); b=rng.uniform(-0.4,0); c0=rng.uniform(0,p/3); C=3
    f=lambda x: c0+b*x+a*x*x/(2*p)   # f'=b+a x/p in [-0.4,1]: shallow, V<=1.4
    fp=lambda x: b+a*np.asarray(x)/p
    P=[(x,y) for x in range(p) for y in range(int(np.floor(f(x)))+1,int(np.floor(f(x)))+1+C) if 0<=y<p]
    V=1.4; W=max(1,int(np.sqrt(p/(8*V*1)))); Q=max(1,int(np.ceil(np.sqrt(W/C))))
    print(p,len(P),check(p,f,fp,P,C,V,W,Q))
