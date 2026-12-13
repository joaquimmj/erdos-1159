from gf import *
import collections
from load27 import roots_count
for (p,r,s,t) in [(3,5,3,4),(3,4,3,4),(3,5,3,5)]:
    F=make_field(p,r); u,v,up,vp=params(s,t); m1=F['neg'](1)
    J=collections.Counter()
    for gam in F['exp']:
        J[(roots_count(F,s,t,1,gam,u,v,up,vp),roots_count(F,s,t,m1,gam,u,v,up,vp))]+=1
    print((p,r,s,t),dict(sorted(J.items())))
