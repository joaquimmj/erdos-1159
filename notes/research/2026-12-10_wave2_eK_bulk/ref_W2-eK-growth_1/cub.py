import numpy as np,sys
def run(p):
    P=np.array([(1,y,z) for y in range(p) for z in range(p)]+[(0,1,z) for z in range(p)]+[(0,0,1)])
    best=None
    sq={}
    for y in range(p): sq.setdefault(y*y%p,[]).append(y)
    for a in range(p):
        for b in range(p):
            if (4*a**3+27*b*b)%p==0: continue
            pts=[(1,x,y) for x in range(p) for y in sq.get((x**3+a*x+b)%p,[])]+[(0,0,1)]  # (Z=1? use (z,x,y)) point at infinity (0:1:0)->here coords (z,x,y)
            # homogeneous (Z,X,Y): Y^2 Z = X^3 + a X Z^2 + b Z^3; inf point (0,0,1)
            B=np.array(pts).T
            C=((P@B)%p==0).sum(1)
            assert C.max()<=3
            e=int((C==0).sum())
            if best is None or e<best[0]: best=(e,a,b,len(pts))
    return best
for p in map(int,sys.argv[1:]): print(p,run(p))
