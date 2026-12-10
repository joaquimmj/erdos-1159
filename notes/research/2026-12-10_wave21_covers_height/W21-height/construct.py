# Constructibility of M(S) from a frame, and exact integer (char 0) propagation.
import itertools, math, sys
from geom import *
def prim(v):
    g=0
    for x in v: g=math.gcd(g,x)
    if g==0: return None,0
    v=tuple(x//g for x in v)
    # sign normalisation
    for x in v:
        if x!=0:
            if x<0: v=tuple(-y for y in v)
            break
    return v,g
def find_order(n,lines,frame):
    """greedy BFS closure: a point is constructible once it lies on two M-lines each having >=2 constructed pts.
    returns (order list of (pt, (a,b),(c,d)) , set constructed)"""
    ptlines=[[] for _ in range(n)]
    for li,L in enumerate(lines):
        for x in L: ptlines[x].append(li)
    known=set(frame); order=[]; depth={x:0 for x in frame}
    changed=True
    while changed:
        changed=False
        # lines with >=2 known points, determined
        new=[]
        for x in range(n):
            if x in known: continue
            good=[]
            for li in ptlines[x]:
                kn=[y for y in lines[li] if y in known]
                if len(kn)>=2: good.append((li,kn))
            if len(good)>=2:
                # pick pair of lines minimizing depth
                best=None
                for (l1,k1),(l2,k2) in itertools.combinations(good,2):
                    a,b=sorted(k1,key=lambda y:depth[y])[:2]; c,d=sorted(k2,key=lambda y:depth[y])[:2]
                    dd=1+max(depth[a],depth[b],depth[c],depth[d])
                    if best is None or dd<best[0]: best=(dd,(a,b),(c,d))
                new.append((x,best))
        for x,best in new:  # layer-synchronous
            known.add(x); depth[x]=best[0]; order.append((x,best[1],best[2])); changed=True
    return order,known,depth
def frames(n,lines,S=None):
    """all 4-subsets with no 3 on a common M-line (in canonical order)"""
    coll=set()
    for L in lines:
        for t in itertools.combinations(L,3): coll.add(t)
    for f in itertools.combinations(range(n),4):
        if any(t in coll for t in itertools.combinations(f,3)): continue
        yield f
def best_frame(n,lines,maxtry=None):
    best=None;cnt=0
    for f in frames(n,lines):
        order,known,depth=find_order(n,lines,f)
        key=(len(known),-max(depth.values()))
        if best is None or key>best[0]: best=(key,f,order,depth)
        cnt+=1
        if maxtry and cnt>=maxtry: break
        if len(known)==n and maxtry is None and cnt>200: break
    return best
FRAMEVEC=[(1,0,0),(0,1,0),(0,0,1),(1,1,1)]
def propagate_int(n,frame,order):
    """exact integer primitive vectors; records step gcds (primes dividing them are excluded chars)"""
    V={}; stepg=[]
    for x,v in zip(frame,FRAMEVEC): V[x]=v
    for x,(a,b),(c,d) in order:
        L1,g1=prim(cross(V[a],V[b])); L2,g2=prim(cross(V[c],V[d]))
        if L1 is None or L2 is None: return None,'coincident points in char0 at %d'%x
        P,g3=prim(cross(L1,L2))
        if P is None: return None,'coincident lines in char0 at %d'%x
        V[x]=P; stepg += [g1,g2,g3]
    return V,stepg
def propagate_mod(n,frame,order,q):
    V={}
    for x,v in zip(frame,FRAMEVEC): V[x]=v
    for x,(a,b),(c,d) in order:
        L1=cross(V[a],V[b]); L2=cross(V[c],V[d])
        L1=tuple(t%q for t in L1); L2=tuple(t%q for t in L2)
        if not any(L1) or not any(L2): return None
        P=tuple(t%q for t in cross(L1,L2))
        if not any(P): return None
        V[x]=P
    return V
def check_mod(n,lines,V,q):
    """is V (dict over all n pts, mod q) a realisation of M: collinear triples on lines, all others non-collinear"""
    coll=set()
    for L in lines:
        for t in itertools.combinations(L,3): coll.add(t)
    for t in itertools.combinations(range(n),3):
        d=det3(V[t[0]],V[t[1]],V[t[2]])%q
        if (t in coll) != (d==0): return False
    return True
