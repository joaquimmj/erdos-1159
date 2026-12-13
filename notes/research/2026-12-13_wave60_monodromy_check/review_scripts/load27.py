from gf import *
import collections,sys
def roots_count(F,s,t,kap,gam,u,v,up,vp):
    A=F['pw'](kap,v); B=F['mul'](F['pw'](kap,u),F['pw'](gam,vp)); Cc=F['pw'](gam,up)
    cnt=0
    for a in F['exp']:
        val=F['add'](F['add'](F['mul'](A,F['pw'](a,t)),F['neg'](F['mul'](B,F['pw'](a,s)))),F['neg'](Cc))
        if val==0: cnt+=1
    return cnt
if __name__=="__main__":
  for (p,r) in [(3,2),(3,3),(3,4),(3,5),(7,1),(13,1),(31,1),(37,1)]:
      F=make_field(p,r); q=F['q']
      s,t=1,3; u,v,up,vp=params(s,t)
      one=1 if r>1 else 1; m1=F['neg'](1)
      loads=collections.Counter()
      for gam in F['exp']:
          loads[roots_count(F,s,t,1,gam,u,v,up,vp)+roots_count(F,s,t,m1,gam,u,v,up,vp)]+=1
      print(p,r,q,dict(sorted(loads.items())))
