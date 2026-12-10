import random, sys, json
from math import comb
def inv(a,p): return pow(a%p,p-2,p)
def norm(v,p):
    v=[c%p for c in v]
    for i in (2,0,1):
        if v[i]: t=inv(v[i],p); return tuple(c*t%p for c in v)
def allpts(p):
    return [(x,y,1) for x in range(p) for y in range(p)]+[(1,m,0) for m in range(p)]+[(0,1,0)]
def matinv(A,p):
    n=3; M=[list(A[i])+[int(i==j) for j in range(n)] for i in range(n)]
    for c in range(n):
        r=next(r for r in range(c,n) if M[r][c]%p); M[c],M[r]=M[r],M[c]
        t=inv(M[c][c],p); M[c]=[x*t%p for x in M[c]]
        for r in range(n):
            if r!=c and M[r][c]: f=M[r][c]; M[r]=[(x-f*y)%p for x,y in zip(M[r],M[c])]
    return [row[n:] for row in M]
def onl(P,l,p): return sum(a*b for a,b in zip(P,l))%p==0
def tangents(S,p):
    out=[]
    for l in allpts(p):
        on=[P for P in S if onl(P,l,p)]
        if len(on)==1: out.append((l,on[0]))
    return out
def transform(S,p,l,P0):
    Q=next(X for X in allpts(p) if onl(X,l,p) and norm(X,p)!=norm(P0,p))
    Z=next(X for X in allpts(p) if not onl(X,l,p))
    B=[[Q[i],P0[i],Z[i]] for i in range(3)]  # columns Q,P0,Z
    A=matinv(B,p)
    return [norm([sum(A[r][i]*P[i] for i in range(3)) for r in range(3)],p) for P in S]
# bivariate polys: dict (i,j)->coef  for T^i M^j
def bmul(a,b,p):
    r={}
    for (i,j),x in a.items():
        for (k,l),y in b.items():
            r[(i+k,j+l)]=(r.get((i+k,j+l),0)+x*y)%p
    return {k:v for k,v in r.items() if v}
def redei(U,p):
    R={(0,0):1}
    for (a,b) in U: R=bmul(R,{(1,0):1,(0,1):a%p,(0,0):(-b)%p},p)
    return R
def divTp(R,p):
    # divide by T^p - T in T; returns Q, rem
    R=dict(R); Q={}
    degT=max(i for i,j in R) if R else -1
    for i in range(degT,p-1,-1):
        for (ii,j) in [k for k in R if k[0]==i]:
            c=R.pop((ii,j))
            Q[(i-p,j)]=(Q.get((i-p,j),0)+c)%p
            k=(i-p+1,j); R[k]=(R.get(k,0)+c)%p
            if R[k]==0: R.pop(k)
    return {k:v for k,v in Q.items() if v},R
def evalM(G,m,p,d):
    c=[0]*(d+1)  # c[i] coef of T^i
    for (i,j),x in G.items(): c[i]=(c[i]+x*pow(m,j,p))%p
    return c
def roots_mult(c,p):
    # c low->high monic poly; returns dict root->mult, and leftover degree
    c=c[:]; e={}
    for r in range(p):
        while len(c)>1:
            # synthetic division by (T-r)
            n=len(c)-1; q=[0]*n; acc=0
            for k in range(n,-1,-1):
                acc=(acc*r+c[k])%p
                if k>0: q[k-1]=acc
            if acc==0: c=q; e[r]=e.get(r,0)+1
            else: break
    return e,len(c)-1
def G_only_analysis(G,p,C):
    """Use ONLY G. Returns dict with checks and reconstructed w."""
    d=max(i for i,j in G)
    res={'d':d}
    # (R)
    res['R']=all(j<=d-i for (i,j) in G) and G.get((d,0))==1 and all(not(i==d and j>0) for (i,j) in G)
    E=[]
    for m in range(p):
        e,left=roots_mult(evalM(G,m,p,d),p)
        if left: res['S']=False; return res
        E.append(e)
    res['maxe']=max(max(e.values(),default=0) for e in E)
    res['S']=res['maxe']<=C-1
    # g_i = [M^i] r_i, r_i = coef of T^{d-i}
    g=[G.get((d-i,i),0) if i<=d else 0 for i in range(p)]
    g[0]=1
    ps=[0]*p
    for k in range(1,p):
        s=k*g[k]+sum(g[i]*ps[k-i] for i in range(1,k)); ps[k]=(-s)%p
    ps[0]=d%p
    # residues W_u for u=-a : ps_k = sum_a y_a (-a)^k
    y=[]
    for a in range(p):
        u0=(-a)%p
        val=ps[0]-sum(comb(p-1,k)*ps[k]*pow((-u0)%p,p-1-k,p) for k in range(p))
        y.append(val%p)
    res['y']=y
    if max(y)>C-1 or sum(y)!=p+d: res['V']=False; return res
    f=[1]
    for a in range(p):
        for _ in range(y[a]):
            nf=[0]*(len(f)+1)
            for i,x in enumerate(f): nf[i]=(nf[i]+a*x)%p; nf[i+1]=(nf[i+1]+x)%p
            f=nf
    fh=f[::-1]
    res['V']=all(fh[i]==g[i] for i in range(1,p))
    s=p+d+1
    lhs=sum(x*(x+1) for e in E for x in e.values())+sum(t*(t+1) for t in y)
    res['ii_excess']=lhs-s*(s-1)
    w={}
    for a in range(p):
        for b in range(p):
            pi=sum(E[m].get((b-a*m)%p,0)+1 for m in range(p))+y[a]+1
            q,r=divmod(pi-s,p)
            assert r==0,"nonintegral"
            w[(a,b)]=q
    res['w']=w
    return res
def full(S,p,C):
    out=[]
    for l,P0 in tangents(S,p):
        T=transform(S,p,l,P0)
        assert (0,1,0) in T and sum(1 for P in T if P[2]==0)==1
        U=[(P[0],P[1]) for P in T if P[2]==1]
        R=redei(U,p)
        G,rem=divTp(R,p)
        # rem coefficients must vanish on F_p
        remok=all( sum(v*pow(m,j,p) for (i,j),v in rem.items() if i==ii)%p==0 for ii in set(i for i,j in rem) for m in range(p))
        res=G_only_analysis(G,p,C)
        ok=remok and res['R'] and res['S'] and res.get('V') and res.get('ii_excess')==0 and {k for k,v in res['w'].items() if v==1}==set(U) and set(res['w'].values())<={0,1}
        out.append(ok)
    return out
