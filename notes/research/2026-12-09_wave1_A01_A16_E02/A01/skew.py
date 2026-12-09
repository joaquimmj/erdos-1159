import numpy as np, sys, random
def pts(p,F):
    # projective points of F(x,y,z)=0
    P=[]
    for x in range(p):
        for y in range(p):
            if F(x,y,1)%p==0: P.append((x,y,1))
    for x in range(p):
        if F(x,1,0)%p==0: P.append((x,1,0))
    if F(1,0,0)%p==0: P.append((1,0,0))
    return np.array(P,dtype=np.int64)
def lines(p):
    L=[(a,b,1) for a in range(p) for b in range(p)]+[(a,1,0) for a in range(p)]+[(1,0,0)]
    return np.array(L,dtype=np.int64)
def hits(p,P,L):
    return ((L@P.T)%p==0)  # lines x points
random.seed(1)
for p in [11,13,17,19,23,29,31,37,41,43,47,53,59,61]:
    L=lines(p)
    conic=lambda x,y,z: x*x+3*y*y-5*z*z+x*y
    cub=lambda x,y,z: y*y*z-(x**3+2*x*z*z+7*z**3)
    cub2=lambda x,y,z: x**3+y**3+z**3+3*x*y*z+ x*x*z
    res=[]
    for curves in ([conic],[cub],[conic,cub],[conic,cub,cub2]):
        H=np.zeros(len(L),bool)
        for F in curves:
            P=pts(p,F); H|=hits(p,P,L).any(1)
        res.append(round(1-H.mean(),3))
    print(p,res,flush=True)
print("predicted: conic 1/2, cubic 1/3, conic+cubic 1/6, +cubic 1/18=%.3f"%(1/18))
