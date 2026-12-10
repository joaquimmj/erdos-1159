import numpy as np, math
for p in (31,61,101,151):
    pts=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    P=np.array(pts); N=len(P)
    a,b=2,3
    C=[i for i,(x,y,z) in enumerate(pts) if z==1 and (y*y-(x**3+a*x+b))%p==0]+[pts.index((0,1,0))]
    h=((P@P[C].T)%p==0).sum(1)
    d=np.bincount(h)/N; eta=d[0]
    tail=[d[k:].sum() for k in range(len(d))]
    astar=max(k for k in range(len(d)) if tail[k]>=eta)
    lnN=math.log(N)
    print(p,len(C),np.round(d,3),"a*",astar,"lower a*lnN/ln(1/eta)=%.2f = %.3f lnN"%(astar*lnN/math.log(1/eta),astar/math.log(1/eta)),"1.82lnN=%.2f upper 3lnN/ln3=%.2f"%(1.82*lnN,3*lnN/math.log(3)))
