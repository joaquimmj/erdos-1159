import itertools,sys
from chk import pts
q=int(sys.argv[1]); l=int(sys.argv[2])
P=pts(q)
inc=[[i for i,p in enumerate(P) if sum(a*b for a,b in zip(L,p))%q==0] for L in P]
hits=0;best=999
uvs=[(0,0),(0,1)]+[(1,t) for t in range(q)]
for (u,v) in uvs:
  for c in itertools.product(range(q),repeat=6):
    c1,c2,c3,c4,c5,c6=c
    def f(x,y,z): return (x**3*y-(1+l)*x*x*y*y+l*x*y**3 + z*(u*x*x*y+v*x*y*y) + z*z*(c1*x*x+c2*x*y+c3*y*y)+z**3*(c4*x+c5*y)+c6*z**4)%q
    Z=[f(*p)==0 for p in P]
    cnt=[sum(Z[i] for i in I) for I in inc]
    if max(cnt)<=4:
      m=cnt.count(0); best=min(best,m)
      if m==0: hits+=1
print("hits",hits,"best",best)
