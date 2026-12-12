"""Independent re-check of A15 claims (T1,T2,T3,T5 + saturation + uniqueness)."""
import sys, random, itertools, json
import numpy as np
from math import comb

def pts(p):
    out=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    return out
def norm(v,p):
    v=[t%p for t in v]
    for i in (2,1,0):
        if v[i]:
            inv=pow(v[i],p-2,p); return tuple((t*inv)%p for t in v)
def dot(a,b,p): return (a[0]*b[0]+a[1]*b[1]+a[2]*b[2])%p
def loads(S,p,P):
    return {l:sum(1 for s in S if dot(s,l,p)==0) for l in P}
def minimalize(S,p,P):
    S=list(S); random.shuffle(S)
    while True:
        L=loads(S,p,P)
        for s in S:
            if all(L[l]>=2 for l in P if dot(s,l,p)==0):
                S.remove(s); break
        else: return S
def monos(d): return [(i,j,d-i-j) for i in range(d+1) for j in range(d+1-i)]
def rank_null(M,p):
    M=M.copy()%p; r,c=M.shape; piv=[]; row=0
    for col in range(c):
        if row>=r: break
        nz=np.nonzero(M[row:,col])[0]
        if len(nz)==0: continue
        k=row+nz[0]; M[[row,k]]=M[[k,row]]
        M[row]=(M[row]*pow(int(M[row,col]),p-2,p))%p
        for i in range(r):
            if i!=row and M[i,col]: M[i]=(M[i]-M[i,col]*M[row])%p
        piv.append(col); row+=1
    free=[j for j in range(c) if j not in piv]; basis=[]
    for f in free:
        v=np.zeros(c,dtype=np.int64); v[f]=1
        for i,pc in enumerate(piv): v[pc]=(-M[i,f])%p
        basis.append(v)
    return basis
def logder(S,p,d,P):
    ms=monos(d); m=len(ms); rows=[]
    for s in S:
        for z in P:
            if dot(s,z,p): continue
            mv=[(pow(z[0],a,p)*pow(z[1],b,p)*pow(z[2],c,p))%p for (a,b,c) in ms]
            row=np.zeros(3*m,dtype=np.int64)
            for k in range(3): row[k*m:(k+1)*m]=[(s[k]*t)%p for t in mv]
            rows.append(row)
    # vanishing at p+1 points of a line suffices since d<p: s.theta(z) restricted to line has degree d
    return rank_null(np.array(rows,dtype=np.int64),p),ms
# polynomial utilities: univariate as lists, bivariate as dict
def upoly_mul(a,b,p):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    return r
def upow(a,e,p):
    r=[1]
    for _ in range(e): r=upoly_mul(r,a,p)
    return r
def theta_on_line(comps,ms,u,v,p):
    """theta(u+t v) as 3 univariate polys in t"""
    lin=[[u[i]%p,v[i]%p] for i in range(3)]
    cache={}
    out=[[0]*(max(a+b+c for a,b,c in ms)+1) for _ in range(3)]
    for k,(a,b,c) in enumerate(ms):
        mono=upoly_mul(upoly_mul(upow(lin[0],a,p),upow(lin[1],b,p),p),upow(lin[2],c,p),p)
        for i in range(3):
            co=comps[i][k]
            if co:
                for j,x in enumerate(mono): out[i][j]=(out[i][j]+co*x)%p
    return out
def ord_at(poly,t0,p):
    poly=[c%p for c in poly]
    while poly and poly[-1]==0: poly.pop()
    if not poly: return 10**9
    o=0
    while True:
        # synthetic division by (t-t0)
        n=len(poly); q=[0]*(n-1); acc=0
        for i in range(n-1,-1,-1):
            acc=(acc*t0+poly[i])%p
            if i>0: q[i-1]=acc
        if acc!=0: return o
        poly=q; o+=1
        if not poly: return o
def deg(poly):
    d=len(poly)-1
    while d>=0 and poly[d]%len([0]) if False else (d>=0 and poly[d]==0): d-=1
    return d
def cross(a,b,p): return ((a[1]*b[2]-a[2]*b[1])%p,(a[2]*b[0]-a[0]*b[2])%p,(a[0]*b[1]-a[1]*b[0])%p)
def line_basis(Y,P,p):
    on=[z for z in P if dot(Y,z,p)==0]
    return on[0],on[1],on

def analyse(S,p,name,full=True):
    P=pts(p); S=[norm(s,p) for s in S]
    L=loads(S,p,P); n=len(S); d=n-p-1
    res={'name':name,'p':p,'n':n,'d':d,'cap':max(L.values()),'minL':min(L.values())}
    assert min(L.values())>=1
    # minimality
    mini=all(any(L[l]==1 for l in P if dot(s,l,p)==0) for s in S)
    res['minimal']=mini
    if d>p-1 or d<0: res['skip']='n>2p'; return res
    B,ms=logder(S,p,d,P); m=len(ms)
    eul=comb(d+1,2)
    res['nullity']=len(B); res['euler_dim']=eul
    # saturation check: log derivations of degree d-1 should be only Euler multiples (dim comb(d,2))
    if d>=1:
        B1,_=logder(S,p,d-1,P); res['nullity_dminus1']=len(B1); res['euler_dminus1']=comb(d,2)
    # pick theta = non-Euler element: choose basis vector not in Euler span
    # Euler multiples: G*(x,y,z). Build Euler span matrix
    msm=monos(d-1) if d>=1 else []
    idx={mm:k for k,mm in enumerate(ms)}
    E=[]
    for g in msm:
        v=np.zeros(3*m,dtype=np.int64)
        for i in range(3):
            mm=list(g); mm[i]+=1; v[i*m+idx[tuple(mm)]]=1
        E.append(v)
    theta=None
    for b in B:
        M=np.array(E+[b],dtype=np.int64) if E else np.array([b])
        if len(rank_null(M.T,p))==0: theta=b; break
    comps=[theta[i*m:(i+1)*m] for i in range(3)]
    # T1 tangency divisor + T3 + T5-degree
    badtan=0; nY=0
    for Y in P:
        if Y in S: continue
        u,v,on=line_basis(Y,P,p)
        th=theta_on_line(comps,ms,u,v,p)
        g=[sum(Y[i]*th[i][j] for i in range(3))%p for j in range(len(th[0]))]
        # rational points: u + t v (t in F_p) and v
        ok=True; tot=0
        for t0 in range(p):
            z=norm(tuple(u[i]+t0*v[i] for i in range(3)),p)
            o=ord_at(g,t0,p); tot+=o
            if o!=L[z]-1: ok=False
        dg=max([j for j,c in enumerate(g) if c]+[-1])
        oinf=d-dg; tot+=oinf
        if oinf!=L[norm(v,p)]-1: ok=False
        nY+=1
        if not ok: badtan+=1
    res['tangency_divisor_bad']=badtan; res['Y_tested']=nY
    tau={s:sum(1 for l in P if dot(s,l,p)==0 and L[l]==1) for s in S}
    res['min_tau']=min(tau.values()); res['T3_bound']=2*p+1-n; res['T3_ok']=min(tau.values())>=2*p+1-n
    # T2: order of polar at multiple points
    if full:
        bad2=0; cnt=0; rad_bad=0
        for z in P:
            if L[z]<2: continue
            # basis e1,e2 completing z
            def det3(a,b,c): return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))%p
            for a,b in itertools.combinations([(1,0,0),(0,1,0),(0,0,1)],2):
                if det3(z,a,b): e1,e2=a,b; break
            # bivariate expansion of theta(z+s e1+t e2): compute via substitution, polys as dict
            order=pol_order(comps,ms,z,e1,e2,p)
            cnt+=1
            if order!=L[z]: bad2+=1
        res['T2_points']=cnt; res['T2_order_mismatch']=bad2
    return res

def bmul(A,B,p):
    R={}
    for (i,j),a in A.items():
        for (k,l),b in B.items():
            key=(i+k,j+l); R[key]=(R.get(key,0)+a*b)%p
    return {k:v for k,v in R.items() if v}
def bpow(A,e,p):
    R={(0,0):1}
    for _ in range(e): R=bmul(R,A,p)
    return R
def pol_order(comps,ms,z,e1,e2,p):
    lin=[{k:v for k,v in {(0,0):z[i]%p,(1,0):e1[i]%p,(0,1):e2[i]%p}.items() if v} for i in range(3)]
    th=[{} for _ in range(3)]
    pw=[[bpow(lin[i],k,p) for k in range(max(a for a,_,_ in ms)+1)] for i in range(3)]
    for k,(a,b,c) in enumerate(ms):
        mono=bmul(bmul(pw[0][a],pw[1][b],p),pw[2][c],p)
        for i in range(3):
            co=int(comps[i][k])
            if co:
                for key,x in mono.items(): th[i][key]=(th[i].get(key,0)+co*x)%p
    w=[lin[i] for i in range(3)]
    # det(z, w, theta(w)) with z constant vector
    # expand det = sum over permutations
    zc=[{(0,0):z[i]%p} if z[i]%p else {} for i in range(3)]
    def add(A,B,s=1):
        R=dict(A)
        for k,v in B.items(): R[k]=(R.get(k,0)+s*v)%p
        return {k:v for k,v in R.items() if v}
    D={}
    for (i,j,k),sg in [((0,1,2),1),((1,2,0),1),((2,0,1),1),((0,2,1),-1),((2,1,0),-1),((1,0,2),-1)]:
        D=add(D,bmul(bmul(zc[i],w[j],p),th[k],p),sg)
    if not D: return 10**9
    return min(a+b for (a,b) in D)

def read(fn):
    return [tuple(int(t) for t in l.split()) for l in open(fn) if l.strip() and not l.startswith('#')]
def triangle(p):
    sq={(x*x)%p for x in range(1,p)}
    S=[(1,0,0),(0,1,0),(0,0,1)]
    # points on sides with -a a square: standard projective triangle: (0,1,-a),( -a,0,1),(1,-a,0) a in squares
    for a in sq:
        S+= [(0,1,(-a)%p),((-a)%p,0,1),(1,(-a)%p,0)]
    return S

if __name__=="__main__":
    random.seed(1)
    out=[]
    R='/home/user/erdos-1159/results/'
    jobs=[('klein11',read(R+'q11_cap4.txt'),11),('IP24',read(R+'q13_cap5_illes_pisinger24.txt'),13)]
    for p in (5,7,11,13): jobs.append(('triangle%d'%p,triangle(p),p))
    for name,S,p in jobs:
        print(analyse(S,p,name),flush=True)
