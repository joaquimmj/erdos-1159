# Independent check in homogeneous coordinates over F_p: maps Singer indices -> vectors (via x^i in F_p[x]/(f)),
# then checks every line a.x=0 of PG(2,p) meets S in between 1 and K points.
import sys, itertools
sys.path.insert(0,'.')
from singer2 import singer_full, norm
p,K,fn=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
N,D,idx=singer_full(p); inv={i:v for v,i in idx.items()}
S=[inv[int(x)] for x in open(fn).read().split()]
assert len(set(S))==len(S)
# all points of PG(2,p) in normalized form
P=[(1,y,z) for y in range(p) for z in range(p)]+[(0,1,z) for z in range(p)]+[(0,0,1)]
assert len(P)==N and set(norm(v,p) for v in P)==set(idx.keys())
lo,hi=10**9,0
for a in P:
    c=sum(1 for v in S if (a[0]*v[0]+a[1]*v[1]+a[2]*v[2])%p==0)
    lo=min(lo,c); hi=max(hi,c)
print(f"p={p} |S|={len(S)} min line count={lo} max={hi} -> {'BLOCKING cap '+str(hi) if lo>=1 else 'not blocking'}")
