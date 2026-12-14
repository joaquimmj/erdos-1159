import sys; sys.path.insert(0,'.')
from hj import *
import time
# Hesse at p=7
p=7; F=GF(p); z=2  # 2^3=8=1
H=[]
for k in range(3):
    w=pow(z,k,p)
    H+= [(0,1,(-w)%p),((-w)%p,0,1),(1,(-w)%p,0)]
print("Hesse p=7", obstruction(F,H,want_rank=True))
# whole plane small p
for p in (3,5,7):
    F=GF(p)
    pts=[(x,y,1) for x in range(p) for y in range(p)]+[(1,m,0) for m in range(p)]+[(0,1,0)]
    t=time.time(); print("PG(2,%d) all points"%p, obstruction(F,pts,want_rank=True), round(time.time()-t,2))
# Baer
for (p,r) in ((3,2),(5,2)):
    F=GF(p,r); sub=F.frob_fixed(1)
    allp=[(x,y,1) for x in range(F.q) for y in range(F.q)]+[(1,m,0) for m in range(F.q)]+[(0,1,0)]
    B=[P for P in allp if all(c in sub for c in P)]
    print("Baer in PG(2,%d)"%F.q, len(B), line_loads(F,normalise(F,np.array(B))[0]), obstruction(F,B,want_rank=True))
