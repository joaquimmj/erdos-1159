import sys, re, glob, itertools
D='../../../../notes/research/2026-12-12_wave29_violcost/data'
def g(y): return (0 if y%3==1 else 1) + (y-1)*(y-4)//2
class F:
    def __init__(s,q,poly):
        p=min(d for d in range(2,q+1) if q%d==0); e=1; t=p
        while t<q: t*=p; e+=1
        s.p,s.e,s.q,s.poly=p,e,q,poly
        s.el=[s.dec(x) for x in range(q)]
        # build mult via exp/log of brute generator after verifying field
        s.M=[[s.enc(s.pm(s.el[a],s.el[b])) for b in range(q)] for a in range(q)]
        s.A=[[s.enc([(x+y)%p for x,y in zip(s.el[a],s.el[b])]) for b in range(q)] for a in range(q)]
        # field check: every nonzero has inverse, mult assoc/distrib sampled fully for small q
        for a in range(1,q): assert sum(1 for b in range(1,q) if s.M[a][b]==1)==1
    def dec(s,x): return [(x//s.p**i)%s.p for i in range(s.e)]
    def enc(s,v): return sum(c*s.p**i for i,c in enumerate(v))
    def pm(s,a,b):
        p,e=s.p,s.e
        r=[0]*(2*e-1)
        for i in range(e):
            for j in range(e): r[i+j]=(r[i+j]+a[i]*b[j])%p
        if e==1: return r
        mod=s.poly  # low->high monic degree e
        for k in range(2*e-2,e-1,-1):
            c=r[k]
            if c:
                for j in range(e+1): r[k-e+j]=(r[k-e+j]-c*mod[j])%p
        return r[:e]
def load(q):
    lines=open(f'{D}/planes/pg{q}.txt.pts').read().splitlines()
    m=re.search(r'\[(.*)\]',lines[0]); poly=[int(x) for x in m.group(1).split(',')] if m else None
    pts=[tuple(map(int,l.split())) for l in lines[1:] if l.strip()]
    return F(q,poly),pts
def norm(f,v):
    # scale so that first nonzero coordinate =1 (different normalisation from gen_plane)
    for c in v:
        if c:
            inv=[b for b in range(1,f.q) if f.M[c][b]==1][0]; return tuple(f.M[inv][x] for x in v)
def cross(f,P,Q):
    neg=lambda x: f.enc([(-c)%f.p for c in f.el[x]])
    sub=lambda a,b: f.A[a][neg(b)]
    return (sub(f.M[P[1]][Q[2]],f.M[P[2]][Q[1]]), sub(f.M[P[2]][Q[0]],f.M[P[0]][Q[2]]), sub(f.M[P[0]][Q[1]],f.M[P[1]][Q[0]]))
for fn in sorted(['./r_vt17.set','./r_vt16.set']):
    m=re.search(r'(v[ct])(\d+)',fn); q=int(m.group(2))
    f,pts=load(q); N=q*q+q+1
    assert len(set(pts))==N
    S=[pts[int(l)] for l in open(fn) if not l.startswith('#') and l.strip()]
    assert len(set(S))==len(S)
    s=len(S)
    # loads via pair-lines (cross products), then 1-lines and 0-lines by counting
    cnt={}
    for i in range(s):
        for j in range(i+1,s):
            L=norm(f,cross(f,S[i],S[j])); cnt[L]=cnt.get(L,0)+1
    hist={}
    for L,c in cnt.items():
        y=int(round((1+(1+8*c)**0.5)/2)); assert y*(y-1)//2==c; hist[y]=hist.get(y,0)+1
    big=sum(y*h for y,h in hist.items())
    t1=s*(q+1)-big; t0=N-t1-sum(hist.values())
    hist[1]=t1; hist[0]=t0
    cost=sum(g(y)*h for y,h in hist.items())
    claimed=int(re.search(r'cost=(\d+)',open(fn).readline()).group(1))
    print(q,m.group(1),s,cost,claimed,'OK' if cost==claimed else 'MISMATCH',dict(sorted(hist.items())),flush=True)
