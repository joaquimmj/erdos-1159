import sys,numpy as np
from pgrev import *
fn,p,K=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
S=read(fn); Sn=set(norm(s,p) for s in S)
assert len(Sn)==len(S), "dup"
ld,_,_=loads(np.array(sorted(Sn)),p)
h=np.bincount(ld)
print(fn.split('/')[-1],"|S|=",len(S),"min",ld.min(),"max",ld.max(),"hist",dict(enumerate(h.tolist())),"OK" if ld.min()>=1 and ld.max()<=K else "FAIL")
