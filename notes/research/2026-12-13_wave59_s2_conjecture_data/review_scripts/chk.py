# Independent re-check of stored models using own PG(2,p) (prime p) incidence via dot products.
import json, glob, itertools
from fractions import Fraction as Fr
from lemE import solve4
_cache={}
def field(q):
    if q in (2,3,5,7,11,13):
        return (lambda a,b:(a+b)%q),(lambda a,b:(a*b)%q)
    assert q==9  # GF(9)=F3[i]/(i^2+1), element a+3b <-> a+b i
    def ad(u,v): return (u%3+v%3)%3+3*((u//3+v//3)%3)
    def mu(u,v):
        a,b=u%3,u//3; c,d=v%3,v//3
        return (a*c-b*d)%3+3*((a*d+b*c)%3)
    return ad,mu
def plane(p):
    if p in _cache: return _cache[p]
    ad,mu=field(p)
    pts=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    lines=pts
    L=[[i for i,P in enumerate(pts) if ad(ad(mu(a,P[0]),mu(b,P[1])),mu(c,P[2]))==0] for (a,b,c) in lines]
    assert all(len(l)==p+1 for l in L)
    thr=[[j for j,l in enumerate(L) if i in l] for i in range(len(pts))]
    _cache[p]=(pts,L,thr)
    return pts,L,thr
def tier_ok(loads,d):
    n=len(loads)
    if n==0: return True
    if d==0: return True
    S=sum(loads)
    if d>=1 and not (n<=S<=4*n): return False
    if d>=2 and sum((v-1)*(4-v) for v in loads)<0: return False
    if d>=3 and any(b<0 for b in solve4([sum(v**k for v in loads) for k in range(4)])): return False
    return True
def check(p,S,C,d,prof0=(0,2),others=None):
    pts,L,thr=plane(p); x=[0]*len(pts)
    for i in S: x[i]=1
    ld=[sum(x[i] for i in l) for l in L]
    exact=set(j for c in C for j in thr[c])
    for j in exact:
        if not 1<=ld[j]<=4: return False,'exact'
    O=C[0]
    if x[O]!=prof0[0] or any(ld[j]!=prof0[1] for j in thr[O]): return False,'U2'
    for i in range(len(pts)):
        if not tier_ok([ld[j] for j in thr[i] if j not in exact],d): return False,('pt',i)
    bad=sorted(ld[j] for j in range(len(L)) if j not in exact and not 1<=ld[j]<=4)
    # arc check
    return True,(sum(x),bad)
def is_arc(p,C):
    pts,L,thr=plane(p)
    return all(not any(a in l and b in l and c in l for l in L) for a,b,c in itertools.combinations(C,3))
if __name__=='__main__':
    D='../../../../notes/research/2026-12-13_wave48_multicentre_joint/out/'
    for fn in sorted(glob.glob(D+'*.jsonl')):
        for line in open(fn):
            r=json.loads(line)
            if 'S' not in r or not r.get('S'): continue
            C=r.get('centres',r.get('C')); d=r['d']
            ok,info=check(r['q'],r['S'],C,d)
            print(fn.split('/')[-1],r['q'],'k',len(C),'d',d,ok,info, 'arc' if is_arc(r['q'],C) else 'notarc', 'claimed',r.get('info',{}).get('far_bad_loads'))
