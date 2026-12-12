# Core tools: PG(2,p), Redei polynomial G from line data, checks (R),(S),(V),(ii), reconstruction.
import itertools, random
def inv(a,p): return pow(a%p,p-2,p)

def pg_points(p):
    pts=[]
    for x in range(p):
        for y in range(p): pts.append((x,y,1))
    for x in range(p): pts.append((1,x,0))   # ideal point of slope x : direction (1,x)
    pts.append((0,1,0))                       # vertical direction P0
    return pts
def norm(v,p):
    v=[c%p for c in v]
    for idx in (2,0,1):
        if v[idx]: i=inv(v[idx],p); return tuple(c2*i%p for c2 in v)
def pg_lines(p):
    return [norm(l,p) for l in pg_points(p)]   # same normalisation, dual
def on(P,l,p): return (P[0]*l[0]+P[1]*l[1]+P[2]*l[2])%p==0

# ---- polynomial helpers over F_p (lists, low->high) ----
def pmul(a,b,p):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    return r
def interp(vals,p):
    """coefficients (low->high, length p) of the unique poly of degree<=p-1 with f(m)=vals[m]"""
    # c_i = -sum_m f(m) m^{p-1-i} for i>=1 ; c_0 = f(0)
    c=[0]*p
    c[0]=vals[0]%p
    for i in range(1,p):
        c[i]=(-sum(vals[m]*pow(m,p-1-i,p) for m in range(p)))%p
    return c
def deg(c):
    d=-1
    for i,x in enumerate(c):
        if x: d=i
    return d

def G_from_E(E,p):
    """E[m] = dict c->mult (all m in F_p, same total d). Returns d and list r[k] (poly in M, low->high),
    r_k = coefficient of T^{d-k}, interpolated with degree <= p-1 (the canonical representative)."""
    d=sum(E[0].values())
    assert all(sum(E[m].values())==d for m in range(p))
    coef=[]  # coef[m] = coefficients of G(T,m) high->low (length d+1)
    for m in range(p):
        poly=[1]
        for c,e in E[m].items():
            for _ in range(e): poly=pmul(poly,[(-c)%p,1],p)   # low->high
        coef.append(poly[::-1])  # high->low
    r=[interp([coef[m][k] for m in range(p)],p) for k in range(d+1)]
    return d,r

def check_R(r,p):
    """Redei type: deg r_k <= k (only meaningful for k<=p-1; for k>=p always satisfiable)."""
    return all(deg(r[k])<=k for k in range(len(r)))

def newton_powersums(cvec,K,p):
    """cvec[i] = coefficient c_i of T^{n-i} (c_0=1), returns power sums p_1..p_K (K<=p-1)"""
    ps=[None]*(K+1)
    for k in range(1,K+1):
        ck = cvec[k] if k<len(cvec) else 0
        s=k*ck
        for i in range(1,k):
            ci = cvec[i] if i<len(cvec) else 0
            s+=ci*ps[k-i]
        ps[k]=(-s)%p
    return ps

def vertical_from_G(r,d,p):
    """g_i=[M^i] r_i (i<=p-1). Recover residues W_a (a in F_p) with sum_a W_a (-a)^k = p_k(g), k=1..p-1, sum W = d."""
    g=[1]+[(r[i][i] if i<=d and i<len(r[i]) else 0) for i in range(1,p)]
    ps=newton_powersums(g,p-1,p)
    target=[d%p]+ps[1:]
    # solve Vandermonde: W_a = sum_k target_k * coef ; use inversion: W_a = -sum_{k=0}^{p-1} target_k (-a)^{p-1-k}  (char. fn)
    W=[]
    for a in range(p):
        # indicator [a'=a] = 1-(a'-a)^{p-1} = 1 - sum_k C(p-1,k) (-a)^{p-1-k} a'^k ... use (-a') variable u=-a': [u=-a]
        u0=(-a)%p
        # [u=u0] = 1-(u-u0)^{p-1} = 1 - sum_k binom(p-1,k) u^k (-u0)^{p-1-k}
        from math import comb
        val=0
        # sum_u W_u [u=u0] where target_k = sum_u W_u u^k (u^0 := 1)
        val = 0
        tot=target[0]
        val = tot
        for k in range(p):
            val -= comb(p-1,k)*target[k]*pow((-u0)%p,p-1-k,p)
        W.append(val%p)
    return W,g

def check_V(r,d,p,cap=3):
    """(V): exists y_a in {0..cap} with sum y = p+d and f_i=g_i (i<=p-1).  Returns (ok, y, W)."""
    W,g=vertical_from_G(r,d,p)
    if any(x>cap for x in W): return False,None,W
    y=W[:]  # lifts in 0..cap (p>cap) are unique
    if sum(y)!=p+d: return False,y,W
    # direct check of coefficient condition f_i = g_i, i<=p-1
    f=[1]
    for a in range(p):
        for _ in range(y[a]): f=pmul(f,[a,1],p)
    fh=f[::-1]
    ok=all(fh[i]==g[i] for i in range(1,p))
    return ok,y,W

def second_moment(E,y,p):
    d=sum(E[0].values()); s=p+d+1
    lhs=sum(e*(e+1) for m in range(p) for e in E[m].values())+sum(t*(t+1) for t in y)
    return lhs, s*(s-1)

def reconstruct(E,y,p):
    """w(P)=(pi(P)-s)/p on affine points (a,b), P0, ideal points (m). Returns dict or raises if non-integral."""
    d=sum(E[0].values()); s=p+d+1
    w={}
    for a in range(p):
        for b in range(p):
            pi=sum(E[m].get((b-a*m)%p,0)+1 for m in range(p))+y[a]+1
            q,rem=divmod(pi-s,p)
            w[(a,b)]=q if rem==0 else ('nonint',pi-s)
    w['P0']=(sum(t+1 for t in y)+1-s)/p
    return w,s
