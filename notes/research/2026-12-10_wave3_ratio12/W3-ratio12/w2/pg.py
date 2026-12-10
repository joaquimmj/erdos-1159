import json,sys
import numpy as np
from pgp import *
from redei import *
from foliation import div_mpm
from gen import affine
from eig import neg
sys.path.insert(0,'scratch/atk/W3-ratio12/A03')
from firstint import nullspace
def pg(aff,p,e=None,shift=0):
    H=H_of(aff,p); G,R=divTpT(H,p); K=div_mpm(R,p)
    v1=neg(K,p); v2=G
    d=max(max(i+j for (i,j) in v1),max(i+j for (i,j) in v2))
    if e is None: e=(p-1)*(d-1)-3
    dv={}
    for (i,j),c in v1.items():
        if i: dv[(i-1,j)]=(dv.get((i-1,j),0)+i*c)%p
    for (i,j),c in v2.items():
        if j: dv[(i,j-1)]=(dv.get((i,j-1),0)+j*c)%p
    mons=[(i,j) for i in range(e+1) for j in range(e+1-i)]
    outm=[(i,j) for i in range(e+d+1) for j in range(e+d+1-i)]
    oi={m:k for k,m in enumerate(outm)}
    M=np.zeros((len(outm),len(mons)),dtype=np.int64)
    for c,(i,j) in enumerate(mons):
        if i:
            for (a,b),kc in v1.items(): M[oi[(i-1+a,j+b)],c]+=i*kc
        if j:
            for (a,b),gc in v2.items(): M[oi[(i+a,j-1+b)],c]+=j*gc
        for (a,b),dc in dv.items(): M[oi[(i+a,j+b)],c]+=(1+shift)*dc
    M%=p
    ns=nullspace(M,p)
    return d,e,len(ns)
if __name__=="__main__":
    p=int(sys.argv[1]); P,idx,Lines=build(p)
    S=json.load(open(sys.argv[2]))[int(sys.argv[3])]
    aff,ld=affine(S,p,P,Lines)
    print(len(S),pg(aff,p))
