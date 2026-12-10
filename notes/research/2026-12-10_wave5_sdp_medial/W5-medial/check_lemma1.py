# sanity check of Lemma 1: for each e, #{(x,y,z): x*y,y*z defined, NOT[(e*(x*y))*z == x*(e*(y*z)) both defined]}
#   <= mu1(e)+mu3(e), where mu_k(e) = # non-good quadruples (all 6 products defined & equal) with k-th coordinate e
import sys
from med_exact import load, optable
import numpy as np
def good(op,X,Y,Z,W):
    a=op[X,Y];b=op[Z,W];c=op[X,Z];d=op[Y,W]
    if min(a,b,c,d)<0: return False
    e1=op[a,b];e2=op[c,d]
    return e1>=0 and e1==e2
for fn in sys.argv[1:]:
    p,R=load(fn); op,_=optable(p,R); n=len(R)
    G=np.zeros((n,n,n,n),dtype=bool)
    for X in range(n):
      for Y in range(n):
        for Z in range(n):
          for W in range(n): G[X,Y,Z,W]=good(op,X,Y,Z,W)
    worst=0
    for e in range(n):
        mu=(~G[e]).sum()+(~G[:,:,e,:]).sum()
        fail=0
        for x in range(n):
          for y in range(n):
            s=op[x,y]
            if s<0: continue
            for z in range(n):
              t=op[y,z]
              if t<0: continue
              u=op[e,s]; v=op[e,t]
              l=op[u,z] if u>=0 else -1; r=op[x,v] if v>=0 else -1
              if not(l>=0 and l==r): fail+=1
        assert fail<=mu, (e,fail,mu)
        worst=max(worst,fail/mu if mu else 0)
    print(fn.split('/')[-1],'n',n,'Lemma1 holds for all e; max fail/(mu1+mu3)=%.3f'%worst)
