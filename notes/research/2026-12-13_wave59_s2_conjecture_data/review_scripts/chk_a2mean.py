import sys; sys.path.insert(0,'.')
from mypg import *
import numpy as np
S_all,pl=sets()
for lab,q,S in S_all:
    if q in (9,27): continue
    G=pl(q); x=G.loads(S); C=int(x.max()); k=C-1; inS=np.zeros(G.N,bool); inS[S]=True
    eps=(x-1)%k
    vals=[]
    for l in range(G.N):
        for R in np.nonzero(G.I[l])[0]:
            if inS[R]: continue
            Ls=np.nonzero(G.I[:,R])[0]
            vals.append(int(eps[Ls].sum()-eps[l]))
    print(lab,q,'s/p=%.2f'%(len(S)/q),'C',C,'mean d_m=%.1f (%.2f p)'%(np.mean(vals),np.mean(vals)/q))
