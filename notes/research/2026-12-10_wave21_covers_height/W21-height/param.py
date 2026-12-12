# Generalised construction: closure + 1-parameter choices (point on a determined line) when stalled.
import itertools
from geom import *
from construct import frames
def closure(n,lines,ptlines,known,depth):
    order=[]
    changed=True
    while changed:
        changed=False; new=[]
        for x in range(n):
            if x in known: continue
            good=[]
            for li in ptlines[x]:
                kn=[y for y in lines[li] if y in known]
                if len(kn)>=2: good.append((li,kn))
            if len(good)>=2:
                best=None
                for (l1,k1),(l2,k2) in itertools.combinations(good,2):
                    a,b=sorted(k1,key=lambda y:depth[y])[:2]; c,d=sorted(k2,key=lambda y:depth[y])[:2]
                    dd=1+max(depth[a],depth[b],depth[c],depth[d])
                    if best is None or dd<best[0]: best=(dd,(a,b),(c,d))
                new.append((x,best))
        for x,best in new:
            known.add(x); depth[x]=best[0]; order.append(('C',x,best[1],best[2])); changed=True
    return order
def plan(n,lines,frame):
    ptlines=[[] for _ in range(n)]
    for li,L in enumerate(lines):
        for x in L: ptlines[x].append(li)
    known=set(frame); depth={x:0 for x in frame}
    steps=closure(n,lines,ptlines,known,depth); npar=0
    while len(known)<n:
        # candidates: unknown x on a line with >=2 known pts -> 1 param ; else free point 2 params
        best=None
        for x in range(n):
            if x in known: continue
            for li in ptlines[x]:
                kn=[y for y in lines[li] if y in known]
                if len(kn)>=2:
                    k2=set(known); d2=dict(depth); k2.add(x); d2[x]=1+max(d2[kn[0]],d2[kn[1]])
                    o=closure(n,lines,ptlines,k2,d2)
                    if best is None or len(k2)>best[0]: best=(len(k2),x,(kn[0],kn[1]))
                    break
        if best is None:
            x=min(set(range(n))-known); known.add(x); depth[x]=0; steps.append(('F',x)); npar+=2
        else:
            _,x,(a,b)=best; known.add(x); depth[x]=1+max(depth[a],depth[b]); steps.append(('P',x,a,b)); npar+=1
        steps+=closure(n,lines,ptlines,known,depth)
    return steps,npar,depth
def best_plan(n,lines,maxtry=300):
    best=None
    for i,f in enumerate(frames(n,lines)):
        if i>=maxtry: break
        st,npar,depth=plan(n,lines,f)
        key=(npar,max(depth.values()))
        if best is None or key<best[0]: best=(key,f,st)
    return best
