import numpy as np, sys
from plane import incid, index_of
for p in [5,7,11,13,17,19,23]:
    P,L=incid(p); N=len(P)
    Y=np.array([(t,pow(t,3,p),1) for t in range(p)]+[(0,1,0)])
    yi=index_of(Y,p); ind=np.zeros(N,int); ind[yi]=1
    loads=ind[L].sum(1); t=np.bincount(loads,minlength=4)
    q=p; pred=[(q*q-1)//3,(q*q-q+4)//2,2*q-1,(q-1)*(q-2)//6]
    print(p,list(t),pred, loads.max())
