import math
from math import comb, factorial
exec(open('arcs.py').read().split('for a in')[0])
def fixed_pts(d):  # distribution of fixed points of uniform random perm in S_d
    D=lambda n: round(factorial(n)*sum((-1)**i/factorial(i) for i in range(n+1)))
    return {j: comb(d,j)*D(d-j)/factorial(d) for j in range(d+1)}
for d in range(2,13):
    r=fixed_pts(d); best=None
    for i in range(5,101,5):
        b=i/100; dd={}
        for j,pj in r.items():
            for u in range(j+1): dd[u]=dd.get(u,0)+pj*comb(j,u)*b**u*(1-b)**(j-u)
        try: c=cap(dd)
        except Exception as e: continue
        if best is None or c<best[0]: best=(c,b)
    print(d,"cap/ln q = %.4f at density %.2f"%best)
