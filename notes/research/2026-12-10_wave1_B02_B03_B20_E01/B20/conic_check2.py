import numpy as np, sys
from math import gcd
from singer import singer
q=int(sys.argv[1]); Q=q*q
N,D=singer(Q); n=q*q+q+1
nu=np.bincount(D%n,minlength=n)
n_,Dq=singer(q)
T1=np.nonzero(nu==1)[0]; T2=np.nonzero(nu==2)[0]; T0=np.nonzero(nu==0)[0]
Lq=np.zeros((n,n),dtype=bool)
for t in range(n): Lq[t,(Dq+t)%n]=True
for u in range(1,n):
    if gcd(u,n)!=1: continue
    S=np.zeros(n,dtype=bool); S[(u*T1)%n]=True
    inter=(Lq[:,S]).sum(1)
    if inter.max()<=2:
        tang=np.nonzero(inter==1)[0]; ontang=Lq[tang].sum(0)
        print("u",u,"T2 tangents:",np.bincount(ontang[(u*T2)%n]).tolist(),"T0 tangents:",np.bincount(ontang[(u*T0)%n]).tolist())
