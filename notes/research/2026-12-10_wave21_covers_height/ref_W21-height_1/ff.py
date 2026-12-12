# independent finite field + PG(2,q) + matroid embedding search
import itertools, re, sys
def load(path):
    pts=[]
    for line in open(path):
        line=line.split('#')[0].strip()
        if not line: continue
        t=[int(x) for x in re.split(r'[ ,]+',line) if x]
        if len(t)==3: pts.append(tuple(t))
    return pts
class F:
    def __init__(s,q):
        s.q=q
        for p in range(2,q+1):
            if q%p==0: break
        s.p=p; k=0; x=q
        while x>1: x//=p; k+=1
        s.k=k
        if k==1:
            s.add=[[(a+b)%p for b in range(p)] for a in range(p)]
            s.mul=[[(a*b)%p for b in range(p)] for a in range(p)]
        else:
            assert k==2
            # find irreducible x^2 - c1 x - c0
            for c0,c1 in itertools.product(range(p),repeat=2):
                if all((x*x-c1*x-c0)%p for x in range(p)): break
            el=[(a,b) for a in range(p) for b in range(p)]  # a + b x
            idx={e:i for i,e in enumerate(el)}
            def m(u,v):
                a,b=u;c,d=v
                # (a+bx)(c+dx)=ac+(ad+bc)x+bd x^2, x^2=c1 x + c0
                return ((a*c+b*d*c0)%p,(a*d+b*c+b*d*c1)%p)
            s.add=[[idx[((u[0]+v[0])%p,(u[1]+v[1])%p)] for v in el] for u in el]
            s.mul=[[idx[m(u,v)] for v in el] for u in el]
        s.neg=[next(b for b in range(q) if s.add[a][b]==0) for a in range(q)]
        s.inv=[None]+[next(b for b in range(q) if s.mul[a][b]==1) for a in range(1,q)]
    def sub(s,a,b): return s.add[a][s.neg[b]]
def pg(Fq):
    q=Fq.q
    P=[(x,y,1) for x in range(q) for y in range(q)]+[(x,1,0) for x in range(q)]+[(1,0,0)]
    return P
def normz(Fq,v):
    for i in (2,1,0):
        if v[i]:
            iv=Fq.inv[v[i]]; return tuple(Fq.mul[x][iv] for x in v)
    return None
def cross(Fq,a,b):
    m=Fq.mul;s=Fq.sub
    return (s(m[a[1]][b[2]],m[a[2]][b[1]]), s(m[a[2]][b[0]],m[a[0]][b[2]]), s(m[a[0]][b[1]],m[a[1]][b[0]]))
def dot(Fq,a,b):
    m=Fq.mul;ad=Fq.add
    return ad[ad[m[a[0]][b[0]]][m[a[1]][b[1]]]][m[a[2]][b[2]]]
def mlines_prime(S,p):
    Fp=F(p); S=[normz(Fp,tuple(x%p for x in v)) for v in S]
    n=len(S); seen={}
    for i,j in itertools.combinations(range(n),2):
        L=normz(Fp,cross(Fp,S[i],S[j])); seen.setdefault(L,set()).update((i,j))
    return S,[frozenset(v) for v in seen.values()]
def profile(Fq,pts):
    P=pg(Fq); c={}
    for L in P:
        k=sum(1 for v in pts if dot(Fq,v,L)==0); c[k]=c.get(k,0)+1
    return dict(sorted(c.items()))
def embed(n,lines,Fq,maxsol=1,limit=10**7):
    """find injective maps of n matroid points into PG(2,q) realising exactly the given lines (rank-3 simple matroid)."""
    P=pg(Fq)
    colline={}
    for L in lines:
        for i,j in itertools.combinations(sorted(L),2): colline[(i,j)]=L
    def lineof(i,j): return colline[(min(i,j),max(i,j))]
    # frame: 4 points no 3 collinear
    for fr in itertools.combinations(range(n),4):
        if all(len(set(t)&set(lineof(t[0],t[1])))<3 for t in itertools.combinations(fr,3)) and \
           all(not (t[2] in lineof(t[0],t[1])) for t in itertools.combinations(fr,3)): break
    FR=[(1,0,0),(0,1,0),(0,0,1),(1,1,1)]
    # ordering: greedy by number of determined lines
    order=list(fr); rest=set(range(n))-set(fr)
    while rest:
        best=max(rest,key=lambda x: len({lineof(x,y) for y in order if len(lineof(x,y)&set(order))>=2}))
        order.append(best); rest.remove(best)
    sols=[]; cnt=[0]
    def rec(k,V):
        if len(sols)>=maxsol or cnt[0]>limit: return
        if k==n:
            sols.append(dict(V)); return
        x=order[k]; placed=order[:k]
        # constraint lines: for each M-line through x with >=2 placed points -> x on that line
        cons=[]; seenL=set()
        for y in placed:
            L=lineof(x,y)
            if L in seenL: continue
            seenL.add(L)
            pl=[z for z in L if z in V and z!=x]
            if len(pl)>=2: cons.append(normz(Fq,cross(Fq,V[pl[0]],V[pl[1]])))
        cands=P
        if cons:
            cands=[v for v in P if all(dot(Fq,v,c)==0 for c in cons)]
        used=set(V.values())
        for v in cands:
            cnt[0]+=1
            if v in used: continue
            ok=True
            # v must not lie on line(y,z) for placed y,z unless x in that M-line
            for y in placed:
                L=lineof(x,y)
                for z in placed:
                    if z<=y if False else z==y: continue
                    if z in L: continue
                    # v on line V[y]V[z]?  only check pairs y<z
                for z in placed:
                    pass
            # efficient check
            for i,y in enumerate(placed):
                for z in placed[i+1:]:
                    coll = (x in lineof(y,z))
                    d=dot(Fq,v,cross(Fq,V[y],V[z]))
                    if (d==0)!=coll: ok=False;break
                if not ok: break
            if ok:
                V[x]=v; rec(k+1,V); del V[x]
    V={}
    for x,f in zip(fr,FR): V[x]=normz(Fq,f)
    # check frame consistency with matroid already ensured
    rec(4,V)
    return sols
def check_exact(n,lines,Fq,V):
    pts=[V[i] for i in range(n)]
    seen={}
    for i,j in itertools.combinations(range(n),2):
        L=normz(Fq,cross(Fq,pts[i],pts[j])); seen.setdefault(L,set()).update((i,j))
    return set(frozenset(s) for s in seen.values())==set(lines), pts
