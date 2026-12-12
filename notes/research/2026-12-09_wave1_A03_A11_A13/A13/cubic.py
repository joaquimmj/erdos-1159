import numpy as np, sys
def plane(p):
    pts=np.array([(1,a,b) for a in range(p) for b in range(p)]+[(0,1,b) for b in range(p)]+[(0,0,1)])
    inc=(pts@pts.T)%p==0
    return pts,inc
for p in [7,11,13,17,19,23,29,31]:
    pts,inc=plane(p)
    best=None
    for a in range(p):
      for b in range(p):
        if (4*a**3+27*b**2)%p==0: continue
        # points (z,x,y) coordinates: use pts as (z,x,y)
        z,x,y=pts[:,0],pts[:,1],pts[:,2]
        S=((y*y*z - x**3 - a*x*z*z - b*z**3)%p==0)
        loads=inc[:,S].sum(1)
        e=(loads==0).sum(); mx=loads.max()
        if best is None or e<best[0]: best=(e,S.sum(),mx,a,b)
    print(p,"best cubic ext",best[0],"size",best[1],"maxload",best[2],"ratio %.3f"%(best[0]/p**2), "LB",(3*p*p-12*p-4)/12)
