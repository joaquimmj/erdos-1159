import sys,numpy as np,itertools
sys.path.insert(0,'.')
from v import check
from stab import norm
def I31(p,o3,o2):
    s=next(x for x in range(p) if x*x%p==5); phi=(1+s)*pow(2,p-2,p)%p; ip=pow(phi,p-2,p)
    def cyc(v): return [v,(v[1],v[2],v[0]),(v[2],v[0],v[1])]
    pts=[]
    for a,b in itertools.product((1,-1),(1,-1)):
        pts+=cyc((0,a,b*phi))
        pts+=cyc((0,a*ip,b*phi) if o3 else (0,a*phi,b*ip))
        pts+=cyc((a*ip,b*phi,1) if o2 else (a*phi,b*ip,1))
        pts+=[(1,a,b)]
    pts+=[(1,0,0),(0,1,0),(0,0,1)]
    return sorted(set(norm(x,p) for x in pts))
for o3,o2 in itertools.product((0,1),(0,1)):
  for p in (11,19,29,31,41,59,61,71,79,89,101,109):
    S=I31(p,o3,o2); r=check(p,np.array(S)); print(o3,o2,p,len(S),r['E'],r['blocking'],r['minimal'] if r['blocking'] else '',r['spec'])
