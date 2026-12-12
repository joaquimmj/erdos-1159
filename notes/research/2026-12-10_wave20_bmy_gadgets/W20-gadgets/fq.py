# realizability over F_q by backtracking (projective frame fixed)
import itertools
from mat import norm, cross
def dot(a,b,q): return (a[0]*b[0]+a[1]*b[1]+a[2]*b[2])%q
def det(a,b,c,q): return dot(a,cross(b,c),q)
class Cfg:
    def __init__(self,n,L):
        self.n=n; self.L=[tuple(l) for l in L]
        self.col=set()
        for v in self.L:
            for t in itertools.combinations(sorted(v),3): self.col.add(t)
        self.lines_of=[[l for l in self.L if i in l] for i in range(n)]
    def order(self):
        n=self.n
        frame=None
        best=None
        for qd in itertools.combinations(range(n),4):
            if any(t in self.col for t in itertools.combinations(qd,3)): continue
            # score greedy order from this frame
            o=list(qd); rest=set(range(n))-set(qd); cost=0
            while rest:
                def deg(i):
                    return sum(1 for l in self.lines_of[i] if sum(1 for j in l if j in o)>=2)
                i=max(rest,key=lambda i:(deg(i),sum(1 for l in self.lines_of[i] if any(j in o for j in l))))
                d=deg(i); cost+= {0:4,1:2}.get(d,0)
                o.append(i); rest.remove(i)
            if best is None or cost<best[0]: best=(cost,o)
            if best[0]==0: break
        return best[1] if best else None
def plane_pts(q):
    P=[(1,0,0)]+[(a,1,0) for a in range(q)]+[(a,b,1) for a in range(q) for b in range(q)]
    return P
_lc={}
def line_pts(l,q):
    key=(l,q)
    if key in _lc: return _lc[key]
    # two points on l: cross with coordinate lines
    cands=[norm(cross(l,e),q) for e in [(1,0,0),(0,1,0),(0,0,1)] if any(cross(l,e)[k]%q for k in range(3))]
    a=cands[0]; b=next(c for c in cands if c!=a)
    pts=[b]+[norm(tuple(a[k]+t*b[k] for k in range(3)),q) for t in range(q)]
    if len(_lc)>200000: _lc.clear()
    _lc[key]=pts
    return pts
_cache={}
def _pts(q):
    if q not in _cache: _cache[q]=plane_pts(q)
    return _cache[q]
def realizable_fq(C,q,order=None,limit=None):
    n=C.n
    o=order or C.order()
    if o is None: return True
    pos={v:i for i,v in enumerate(o)}
    fr=[(1,0,0),(0,1,0),(0,0,1),(1,1,1)]
    X=[None]*n
    for k in range(4): X[o[k]]=fr[k]
    # precompute for each step: constraint lines (list of earlier point pairs) and noncollinear checks
    steps=[]
    for s in range(4,n):
        i=o[s]; prev=set(o[:s])
        cons=[]
        for l in C.lines_of[i]:
            e=[j for j in l if j in prev]
            if len(e)>=2: cons.append(e)
        nonc=[(j,k) for j,k in itertools.combinations(o[:s],2) if tuple(sorted((i,j,k))) not in C.col]
        steps.append((i,cons,nonc))
    # check frame consistency: no 3 of frame collinear in matroid (assumed)
    cnt=[0]
    def rec(s):
        if s==len(steps): return True
        i,cons,nonc=steps[s]
        if len(cons)>=2:
            l1=norm(cross(X[cons[0][0]],X[cons[0][1]]),q); l2=norm(cross(X[cons[1][0]],X[cons[1][1]]),q)
            if l1==l2: cands=line_pts(l1,q)
            else: cands=[norm(cross(l1,l2),q)]
        elif len(cons)==1:
            cands=line_pts(norm(cross(X[cons[0][0]],X[cons[0][1]]),q),q)
        else: cands=_pts(q)
        for x in cands:
            ok=True
            for e in cons:
                for t in e[2:]:
                    pass
                if det(X[e[0]],X[e[1]],x,q)!=0: ok=False;break
            if not ok: continue
            for j,k in nonc:
                if det(x,X[j],X[k],q)==0: ok=False;break
            if not ok: continue
            X[i]=x
            if rec(s+1): return True
        X[i]=None
        return False
    # also check collinear triples among frame-determined lines: handled since cons uses all earlier points on line
    return rec(0)
