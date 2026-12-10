# pseudo-object: S' = (Weierstrass cubic E minus affine pts on x=0) U (line x=0, incl. O=(0:1:0))
from geom import lines_of
import math
def primes(a,b): return [q for q in range(a,b) if all(q%d for d in range(2,int(q**.5)+1))]
for p in primes(5,32):
    P,L=lines_of(p); idx={v:i for i,v in enumerate(P)}
    N=len(P); win=[s for s in range(4*p+10) if s*s-(4*p+5)*s+4*N<=0]
    ok_all=True; sizes=set()
    for a in range(p):
        for b in range(p):
            if (4*a**3+27*b*b)%p==0: continue
            E=[(x,y,1) for x in range(1,p) for y in range(p) if (y*y-x**3-a*x-b)%p==0]
            S={idx[v] for v in E}|{idx[(0,y,1)] for y in range(p)}|{idx[(0,1,0)]}
            l0=next(i for i,l in enumerate(L) if set(l)=={idx[(0,y,1)] for y in range(p)}|{idx[(0,1,0)]})
            loads=[sum(1 for x in l if x in S) for l in L]
            bad=[i for i in range(N) if not (1<=loads[i]<=4)]
            if bad!=[l0]: ok_all=False
            # linf = z=0 line: tangent at O?
            linf=next(i for i,l in enumerate(L) if set(l)=={idx[(x,1,0)] for x in range(p)}|{idx[(1,0,0)]})
            if loads[linf]!=1: ok_all=False
            sizes.add(len(S))
    print(p,"only bad line is l0 & linf tangent:",ok_all,"sizes",min(sizes),max(sizes),"cap-4 window",win[0],win[-1],"in window:",all(win[0]<=s<=win[-1] for s in sizes))
