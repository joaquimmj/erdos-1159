import math
from math import comb
exec(open('curves.py').read().split('for d in')[0])
from scipy.optimize import brentq
def cap2(dist):  # empties exponent 1, overload exponent 2 (no deletion step)
    L=math.log(1/dist[0]); vmax=max(v for v,p in dist.items() if p>0)
    mean=sum(v*p for v,p in dist.items()); g=lambda k: rate(dist,k)-2*L
    if g(vmax-1e-9)<0: k=vmax
    else: k=brentq(g,mean+1e-9,vmax-1e-9)
    return k/L
print("Poisson-limit (points):", cap2({0:1-1e-4,1:1e-4}))
for d in [2,3,4,5]:
    r=fixed_pts(d); best=None
    for i in range(5,101,5):
        b=i/100; dd={}
        for j,pj in r.items():
            for u in range(j+1): dd[u]=dd.get(u,0)+pj*comb(j,u)*b**u*(1-b)**(j-u)
        c=cap2(dd)
        if best is None or c<best[0]: best=(c,b)
    print(d,"no-deletion cap/ln q = %.4f at density %.2f"%best)
