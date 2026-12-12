import json,sys
import numpy as np
from math import comb
from collections import Counter, defaultdict
from pgp import *
from redei import *
from foliation import div_mpm
from pcurv import todense,dT,dm,mul
def shift(A,c,m0,p):
    D=A.shape[0]
    # A(T+c, m+m0)
    BT=np.zeros((D,D),dtype=np.int64)
    for i in range(D):
        if not A[i].any(): continue
        for k in range(i+1):
            BT[k]=(BT[k]+comb(i,k)*pow(c,i-k,p)*A[i])%p
    B=np.zeros((D,D),dtype=np.int64)
    for j in range(D):
        col=BT[:,j]
        if not col.any(): continue
        for k in range(j+1):
            B[:,k]=(B[:,k]+comb(j,k)*pow(m0,j-k,p)*col)%p
    return B
def mult(A):
    ii,jj=np.nonzero(A)
    return int((ii+jj).min()) if len(ii) else 10**9
def analyze(S,p,P,Lines):
    ld=loads(S,Lines)
    for Qi in S:
        tls=[li for li,L in enumerate(Lines) if ld[li]==1 and Qi in L]
        if tls: break
    aff=normalize(S,P,Lines,p,Qi,tls[0])
    H=H_of(aff,p); G,R=divTpT(H,p); K=div_mpm(R,p)
    d=max(i+j for (i,j) in G); D=p*d+5
    vT=(-todense(K,D,p))%p; vm=todense(G,D,p)
    def apply(F): return (mul(vT,dT(F,p),p,D)+mul(vm,dm(F,p),p,D))%p
    T=np.zeros((D,D),dtype=np.int64); T[1,0]=1
    M=np.zeros((D,D),dtype=np.int64); M[0,1]=1
    a=T.copy(); b=M.copy()
    for _ in range(p): a=apply(a); b=apply(b)
    w=(mul(vT,b,p,D)-mul(vm,a,p,D))%p
    if not w.any(): return None
    st=Counter()
    for m0 in range(p):
        cnt=Counter((bb-m0*aa)%p for aa,bb in aff)
        for c in range(p):
            k=cnt[c]
            st[(k,mult(shift(w,c,m0,p)))]+=1
    return d, mult(w), st
if __name__=="__main__":
    p=int(sys.argv[1]); P,idx,Lines=build(p)
    for S in json.load(open(sys.argv[2]))[:int(sys.argv[3])]:
        r=analyze(S,p,P,Lines)
        if r: print(len(S),r[0],sorted(r[2].items()),flush=True)
