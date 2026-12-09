import json,sys
import numpy as np
from pgp import *
from redei import *
from foliation import div_mpm
def todense(Pd,D,p):
    A=np.zeros((D,D),dtype=np.int64)
    for (i,j),c in Pd.items(): A[i,j]=c%p
    return A
def dT(A,p):
    B=np.zeros_like(A); B[:-1,:]=(A[1:,:]*np.arange(1,A.shape[0])[:,None])%p; return B
def dm(A,p):
    B=np.zeros_like(A); B[:,:-1]=(A[:,1:]*np.arange(1,A.shape[1])[None,:])%p; return B
def mul(A,B,p,D):
    # 2D convolution truncated (we size D big enough)
    from numpy.fft import rfft2
    R=np.zeros((D,D),dtype=np.int64)
    ia,ja=np.nonzero(A)
    for i,j in zip(ia,ja):
        R[i:,j:]+= (A[i,j]*B[:D-i,:D-j])
        R%=p
    return R
def run(S,p,P,Lines):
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
    # v^p = a dT + b dm ; wedge
    w=(mul(vT,b,p,D)-mul(vm,a,p,D))%p
    return len(S), d, bool(w.any())
if __name__=="__main__":
    p=int(sys.argv[1]); P,idx,Lines=build(p); sols=json.load(open(sys.argv[2]))
    for S in sols[:int(sys.argv[3])]: print(run(S,p,P,Lines),flush=True)
