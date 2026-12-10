import sys,numpy as np, itertools, random
from fld import model
for q in [7,13,4,16]:
    N,m,D,Dp=model(q); h=np.bincount(D%m,minlength=m)
    fix=[s for s in range(1,m) if all(h[(P+s)%m]==h[P] for P in range(m))]
    print('q',q,'profile stabilizer shifts',fix,flush=True)
