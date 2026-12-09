import numpy as np, random
from pcurv import *
p=7; d=5; D=p*d+5
def rnd():
    A=np.zeros((D,D),dtype=np.int64)
    for i in range(d+1):
        for j in range(d+1-i): A[i,j]=random.randrange(p)
    return A
vT=rnd(); vm=rnd()
def apply(F): return (mul(vT,dT(F,p),p,D)+mul(vm,dm(F,p),p,D))%p
T=np.zeros((D,D),dtype=np.int64); T[1,0]=1
M=np.zeros((D,D),dtype=np.int64); M[0,1]=1
a=T.copy(); b=M.copy()
for _ in range(p): a=apply(a); b=apply(b)
w=(mul(vT,b,p,D)-mul(vm,a,p,D))%p
print("random field p-closed?", not w.any(), "vp nonzero", a.any() or b.any())
# Hamiltonian-like test: v = (y, x) linear: v^p = v for linear with eigen in F_p
