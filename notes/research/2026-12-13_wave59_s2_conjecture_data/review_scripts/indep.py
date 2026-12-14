# Independent re-implementation (reviewer). Own GF(q) arithmetic, own stabiliser search, own pencil test.
import sys, itertools, re
def prim_poly(p,h):
    # smallest monic primitive poly, lexicographic in coefficient tuple (c0..c_{h-1}) -- convention to decode files
    for co in itertools.product(range(p),repeat=h):
        if co[0]==0: continue
        mod=list(co)+[1]
        # order of x
        cur=[1]+[0]*(h-1)
        for e in range(1,p**h):
            # multiply by x
            cur=[0]+cur
            c=cur[h]; cur=[(cur[i]-c*mod[i])%p for i in range(h)]
            if cur==[1]+[0]*(h-1): break
        if e==p**h-1: return mod
class GF:
    def __init__(s,q):
        p=min(d for d in range(2,q+1) if q%d==0); h=0;r=q
        while r%p==0: r//=p;h+=1
        s.q,s.p,s.h=q,p,h
        enc=lambda v: sum(c*p**k for k,c in enumerate(v))
        dig=lambda a:[(a//p**k)%p for k in range(h)]
        s.A=[[enc([(x+y)%p for x,y in zip(dig(a),dig(b))]) for b in range(q)] for a in range(q)]
        s.Ng=[enc([(-x)%p for x in dig(a)]) for a in range(q)]
        if h==1:
            g=next(g for g in range(2,q) if len({pow(g,e,q) for e in range(q-1)})==q-1) if q>2 else 1
            ex=[pow(g,e,q) for e in range(q-1)]
        else:
            mod=prim_poly(p,h); cur=[1]+[0]*(h-1); ex=[]
            for e in range(q-1):
                ex.append(enc(cur)); cur=[0]+cur; c=cur[h]; cur=[(cur[i]-c*mod[i])%p for i in range(h)]
        s.ex=ex; s.lg={v:i for i,v in enumerate(ex)}
        s.M=[[0]*q for _ in range(q)]
        for a in range(1,q):
            for b in range(1,q): s.M[a][b]=ex[(s.lg[a]+s.lg[b])%(q-1)]
        s.I=[0]+[ex[(-s.lg[a])%(q-1)] for a in range(1,q)]
    def dot(s,u,v):
        A,M=s.A,s.M; return A[A[M[u[0]][v[0]]][M[u[1]][v[1]]]][M[u[2]][v[2]]]
    def norm(s,v):
        for x in v:
            if x: i=s.I[x]; return tuple(s.M[i][y] for y in v)
    def cross(s,u,v):
        A,M,N=s.A,s.M,s.Ng
        return (A[M[u[1]][v[2]]][N[M[u[2]][v[1]]]], A[M[u[2]][v[0]]][N[M[u[0]][v[2]]]], A[M[u[0]][v[1]]][N[M[u[1]][v[0]]]])
def spread(F,i):
    q=F.q
    if i<q*q: return F.norm((i//q,i%q,1))
    m=i-q*q; return F.norm((1,m,0)) if m<q else (0,1,0)
def load(path):
    L=open(path).read().splitlines()
    m=re.match(r"#\s*PG(\d+)\s+(\d+)",L[0])
    body=[l for l in L if l.strip() and not l.startswith('#')]
    if m:
        q=int(m.group(1)); F=GF(q); return F,[spread(F,int(t)) for l in body for t in l.split()]
    mm=re.search(r"PG\(2,\s*(\d+)\)",L[0]) or re.search(r"[pq](\d+)_",path.split('/')[-1])
    q=int(mm.group(1)); F=GF(q)
    return F,sorted(set(F.norm([int(x)%q for x in l.split()[:3]]) for l in body))
def points(q): return [(1,a,b) for a in range(q) for b in range(q)]+[(0,1,b) for b in range(q)]+[(0,0,1)]
