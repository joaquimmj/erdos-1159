from analyze import *
import sys
for p in [13,17,19,23,29,31]:
    res={}
    for a in range(p):
        for b in range(p):
            if (4*a**3+27*b*b)%p==0: continue
            pts=[(x,y,1) for x in range(p) for y in range(p) if (y*y-x**3-a*x-b)%p==0]+[(0,1,0)]
            N=len(pts)
            if N in res: continue
            d=line_stats(pts,p); res[N]=(defect(d),dict(d))
    # cuspidal y^2=x^3 nonsingular part
    cusp=[(t*t%p, t*t*t%p,1) for t in range(1,p)]+[(0,1,0)]
    d=line_stats(cusp,p)
    print(p,'smooth N->D:',{N:res[N][0] for N in sorted(res)},'cusp m',len(cusp),'D',defect(d))
