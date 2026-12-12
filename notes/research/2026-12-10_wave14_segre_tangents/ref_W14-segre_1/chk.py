import itertools, random, json, sys
from collections import Counter
R='/home/user/erdos-1159/results/'
BS='/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/data/best_sets/'
def nz(v,p):
    v=[x%p for x in v]
    for x in v:
        if x: i=pow(x,-1,p); return tuple(y*i%p for y in v)
def plane(p): return sorted({nz(v,p) for v in itertools.product(range(p),repeat=3) if any(v)})
def dot(a,b,p): return sum(x*y for x,y in zip(a,b))%p
def cr(a,b,p): return ((a[1]*b[2]-a[2]*b[1])%p,(a[2]*b[0]-a[0]*b[2])%p,(a[0]*b[1]-a[1]*b[0])%p)
def det(a,b,c,p): return dot(a,cr(b,c,p),p)
def loadtxt(f,p): return [nz(list(map(int,l.split())),p) for l in open(f) if l.strip() and not l.startswith('#')]
def loadjson(f):
    d=json.load(open(f)); p=d['p']; S=[]
    for i in d['points']:
        if i<p*p: S.append(nz((i//p,i%p,1),p))
        elif i<p*p+p: S.append(nz((i-p*p,1,0),p))
        else: S.append((1,0,0))
    return S,p
def run(name,S,p,rs=0,maxtri=300):
    rnd=random.Random(rs); pts=plane(p); s=len(S)
    # random representatives (test scaling invariance)
    sc={P:rnd.randrange(1,p) for P in pts}
    rep={P:tuple(x*sc[P]%p for x in P) for P in pts}  # points
    lsc={L:rnd.randrange(1,p) for L in pts}
    lrep={L:tuple(x*lsc[L]%p for x in L) for L in pts}  # lines
    on={L:[P for P in S if dot(L,P,p)==0] for L in pts}; n={L:len(on[L]) for L in pts}
    thru={P:[L for L in pts if dot(L,P,p)==0] for P in S}
    hist=dict(sorted(Counter(n.values()).items()))
    C=max(hist); assert min(hist)>=1, 'not blocking'
    line=lambda P,Q: nz(cr(P,Q,p),p)
    def lam(P,V,L):
        c=cr(rep[P],rep[V],p); l=lrep[L]
        i=[k for k in range(3) if l[k]][0]; r=c[i]*pow(l[i],-1,p)%p
        assert all((r*l[k]-c[k])%p==0 for k in range(3)); return r
    out={}
    for n0 in range(2,C+1):
        def F(A,X):
            v=1
            for L in thru[A]:
                t=dot(lrep[L],rep[X],p)
                if t: v=v*pow(t,(n[L]-n0)%(p-1),p)%p
            Lx=line(A,X); e=1
            for P in on[Lx]:
                if P!=A: e=e*lam(P,A,Lx)%p
            return v*pow(e,-1,p)%p
        def D(A,X):
            v=1
            for L in thru[A]:
                t=dot(lrep[L],rep[X],p)
                if t: v=v*pow(t,(n[L]-n0)%(p-1),p)%p
            return v
        tri=[t for t in itertools.combinations(S,3) if det(*t,p) and all(n[line(a,b)]==n0 for a,b in ((t[0],t[1]),(t[1],t[2]),(t[0],t[2])))]
        sample=tri if len(tri)<=maxtri else rnd.sample(tri,maxtri)
        vals=Counter(); dv=Counter()
        for A,B,Cc in sample:
            for (X,Y,Z) in [(A,B,Cc),(B,A,Cc)]:
                r=F(X,Z)*F(Y,X)*F(Z,Y)*pow(F(X,Y)*F(Y,Z)*F(Z,X),-1,p)%p
                vals[r if r<=1 else r-p]+=1
                if n0==2:
                    r=D(X,Z)*D(Y,X)*D(Z,Y)*pow(D(X,Y)*D(Y,Z)*D(Z,X),-1,p)%p
                    dv[r if r<=1 else r-p]+=1
        out[n0]=(len(tri),dict(vals),dict(dv))
    h=[sum(abs(n[L]-2) for L in thru[P]) for P in S]
    N2=[sum(1 for L in thru[P] if n[L]==2) for P in S]
    print(f"{name} p={p} s={s} hist={hist} pred F={(-1)**(s+1)} D(n0=2)={(-1)**(s-p-1)}")
    for k,v in out.items(): print('  n0',k,'#tri',v[0],'F',v[1],'D',v[2])
    print(f"  h avg {sum(h)/s:.2f} (s-q-2={s-p-2}) maxN2={max(N2)} minh={min(h)} any N2>=h+2: {any(a>=b+2 for a,b in zip(N2,h))}; sum h check {sum(h)} vs {s*(s-p-2)+2*sum(n[L] for L in n if n[L]==1)}")
for f,p in [('q7_cap4',7),('q11_cap4',11),('q13_cap5',13),('q17_cap5',17),('q19_cap5',19)]:
    run(f,loadtxt(R+f+'.txt',p),p)
for f in ['best_p11.json','best_p17.json','best_p19.json']:
    S,p=loadjson(BS+f); run(f,S,p)
for p in (7,11,13):
    pts=plane(p); run(f'line+conic p={p}',[P for P in pts if (P[0]**2-P[1]*P[2])%p==0 or P[0]==0],p)
    run(f'conic+tangent p={p}',[P for P in pts if (P[0]**2-P[1]*P[2])%p==0 or P[1]==0],p)
