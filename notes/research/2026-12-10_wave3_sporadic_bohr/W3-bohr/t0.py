from core import *
import sys,time
p=101;P=Plane(p)
G=[(63,98),(57,61),(83,49)]
R=P.rho(G); T=int(0.26*p)
m=R<=T; inf={dir_of_gamma(p,a,b) for a,b in G}
print(cap_of(P,m,inf))
rng=np.random.default_rng(0)
t=time.time()
for cap in range(7,12):
    r=greedy_complete(P,np.zeros(p*p,bool),set(),cap,rng)
    print(cap, None if r is None else cap_of(P,*r), time.time()-t)
