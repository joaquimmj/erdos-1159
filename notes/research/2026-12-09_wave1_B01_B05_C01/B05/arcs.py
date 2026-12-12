import math
from scipy.optimize import brentq, minimize_scalar
def rate(dist,kap):
    # Cramer rate I(kap)=sup_th th*kap - ln E e^{th Y}
    f=lambda th: -(th*kap-math.log(sum(p*math.exp(th*v) for v,p in dist.items() if p>0)))
    r=minimize_scalar(f,bounds=(0,60),method='bounded'); return -r.fun
def cap(dist):
    p0=dist[0]; L=math.log(1/p0); vmax=max(v for v,p in dist.items() if p>0)
    mean=sum(v*p for v,p in dist.items())
    g=lambda k: rate(dist,k)-L
    if g(vmax-1e-9)<0: k=vmax
    else: k=brentq(g,mean+1e-9,vmax-1e-9)
    return k/L
for a in [1e-3,0.01,0.05,0.1,0.2,0.3,0.5,0.7,0.9,1.0]:
    d={2:a*a/2,1:a*(1-a),0:1-a+a*a/2}
    print(f"arc of size {a}q: cap/ln q = {cap(d):.4f}")
from math import comb
print("subsets of density b of a curve of degree d with root distribution r (random poly roots):")
# root count distribution of random monic-ish poly of degree d over F_q (q large): cubic: 0:1/3,1:1/2,3:1/6 ; conic: 0:1/2,2:1/2
for name,r in [("conic",{0:.5,2:.5}),("cubic",{0:1/3,1:1/2,3:1/6})]:
    best=None
    for i in range(1,100):
        b=i/100; d={}
        for j,pj in r.items():
            for u in range(j+1): d[u]=d.get(u,0)+pj*comb(j,u)*b**u*(1-b)**(j-u)
        c=cap(d)
        if best is None or c<best[0]: best=(c,b)
    print(name,"best cap/ln q = %.4f at density %.2f"%best)
