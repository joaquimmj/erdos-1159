# independent GF(q) + PG(2,q) + exact flag-zero census (reviewer code)
import itertools, random, sys
def gf(p, r):
    # find irreducible monic poly of degree r
    q = p**r
    if r == 1:
        add = [[(a+b)%p for b in range(p)] for a in range(p)]
        mul = [[(a*b)%p for b in range(p)] for a in range(p)]
        tr = list(range(p))
        return q, add, mul, tr
    def topoly(a): return [(a//p**i)%p for i in range(r)]
    def frompoly(c): return sum(c[i]*p**i for i in range(r))
    for coeffs in itertools.product(range(p), repeat=r):
        # x^r + sum coeffs[i] x^i ; check irreducible by no roots (r<=3)
        if coeffs[0]==0: continue
        if all((pow(x,r,p)+sum(coeffs[i]*pow(x,i,p) for i in range(r)))%p for x in range(p)):
            mod = list(coeffs); break
    def pmul(a,b):
        A,B=topoly(a),topoly(b); c=[0]*(2*r-1)
        for i in range(r):
            for j in range(r): c[i+j]=(c[i+j]+A[i]*B[j])%p
        for k in range(2*r-2, r-1, -1):
            t=c[k]; c[k]=0
            for i in range(r): c[k-r+i]=(c[k-r+i]-t*mod[i])%p
        return frompoly(c[:r])
    add=[[frompoly([(x+y)%p for x,y in zip(topoly(a),topoly(b))]) for b in range(q)] for a in range(q)]
    mul=[[pmul(a,b) for b in range(q)] for a in range(q)]
    tr=[]
    for a in range(q):
        s=0; x=a
        for i in range(r):
            s=add[s][x]; y=x
            for _ in range(p-1): y=mul[y][x]
            x=y  # x^p
        assert s < p, (a,s)
        tr.append(s)
    return q, add, mul, tr

class PG:
    def __init__(s, p, r):
        s.p=p; s.q,s.add,s.mul,s.tr=gf(p,r); q=s.q
        s.inv=[0]*q
        for a in range(1,q):
            for b in range(1,q):
                if s.mul[a][b]==1: s.inv[a]=b
        pts=[]
        for v in itertools.product(range(q),repeat=3):
            if v==(0,0,0): continue
            f=next(x for x in v if x)
            if f==1: pts.append(v)
        s.pts=pts; s.idx={v:i for i,v in enumerate(pts)}; s.n=len(pts)
        s.on=[[i for i,P in enumerate(pts) if s.dot(P,L)==0] for L in pts]
        s.thr=[[] for _ in pts]
        for j,l in enumerate(s.on):
            for i in l: s.thr[i].append(j)
    def dot(s,a,b):
        m=s.mul;ad=s.add
        return ad[ad[m[a[0]][b[0]]][m[a[1]][b[1]]]][m[a[2]][b[2]]]
    def lincomb(s,a,b,t):  # a + t b, normalised
        v=tuple(s.add[a[i]][s.mul[t][b[i]]] for i in range(3))
        f=next(x for x in v if x); iv=s.inv[f]
        return s.idx[tuple(s.mul[iv][x] for x in v)]

def census(G, S):
    q=G.q; p=G.p; Sset=set(S)
    load=[sum(1 for i in G.on[j] if i in Sset) for j in range(G.n)]
    const=partial=zeros=0
    for d in range(G.n):
        lines=G.thr[d]
        for l in lines:
            M0=next(L for L in lines if L!=l)
            # pencil lines M0 + t*l (as dual vectors)
            g=[0]*q
            for t in range(q):
                L=G.lincomb(G.pts[M0],G.pts[l],t)
                g[t]=load[L]-(1 if d in Sset else 0)
            z=0
            for s_ in range(1,q):
                n=[0]*p
                for t in range(q):
                    n[G.tr[G.mul[s_][t]]]+=g[t]
                if min(n)==max(n): z+=1
            if z==q-1: const+=1
            elif z>0: partial+=1; zeros+=z
    return min(load),max(load),const,partial,zeros
