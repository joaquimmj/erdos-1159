import sys,re,os,collections
sys.path.insert(0,'scratch/atk/W2-eK-growth')
from singer2 import singer_full
cache={}
for fn in sys.argv[1:]:
    m=re.search(r'p(\d+)_K(\d+)',fn); p,K=int(m.group(1)),int(m.group(2))
    if p not in cache: cache[p]=singer_full(p)
    N,D,idx=cache[p]; inv={i:v for v,i in idx.items()}
    S=[inv[int(x)] for x in open(fn).read().split()]
    P=[(1,y,z) for y in range(p) for z in range(p)]+[(0,1,z) for z in range(p)]+[(0,0,1)]
    # count via point-line incidence quickly using numpy
    import numpy as np
    A=np.array(P);B=np.array(S).T
    C=((A@B)%p==0).sum(1)
    print(os.path.basename(fn),'|S|',len(S),'ext',int((C==0).sum()),'max',int(C.max()), 'distinct',len(set(S)))
