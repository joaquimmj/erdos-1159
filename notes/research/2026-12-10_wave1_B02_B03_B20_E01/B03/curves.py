import numpy as np, math
def lines_hist(p, F):
    # F(x,y,z) homogeneous; compute points, then per line the count
    pts=[]
    for x in range(p):
        for y in range(p):
            pts.append((x,y,1))
    for x in range(p): pts.append((x,1,0))
    pts.append((1,0,0))
    P=np.array(pts,dtype=np.int64)
    on=np.array([F(*t)%p==0 for t in pts])
    C=P[on]
    inc=(P@C.T)%p==0   # lines indexed same as points (dual coords)
    cnt=inc.sum(axis=1)
    return len(C), np.bincount(cnt)
for p in [101,211]:
    n,h=lines_hist(p, lambda x,y,z: x*x+y*y-z*z)
    print("conic p",p,"pts",n,"hist",h[:4],"miss frac",h[0]/h.sum(), "rho",2/math.log(h.sum()/h[0]))
    n,h=lines_hist(p, lambda x,y,z: y*y*z-(x**3+x*z*z+z**3))
    print("cubic p",p,"pts",n,"hist",h[:5],"miss frac",h[0]/h.sum(),"rho",3/math.log(h.sum()/h[0]))
    n,h=lines_hist(p, lambda x,y,z: x**4+y**4+2*z**4+x*y*z*z+3*x*x*y*y)
    print("quartic p",p,"pts",n,"hist",h[:6],"miss frac",h[0]/h.sum(),"rho",h.nonzero()[0].max()/math.log(h.sum()/h[0]))
print("e=",math.e, "3/ln3=",3/math.log(3),"2/ln2=",2/math.log(2))
