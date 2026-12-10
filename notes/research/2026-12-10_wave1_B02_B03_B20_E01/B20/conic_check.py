import numpy as np, sys
from math import gcd
from singer import singer
q=int(sys.argv[1]); Q=q*q
N,D=singer(Q); n=q*q+q+1
nu=np.bincount(D%n,minlength=n)
n_,Dq=singer(q)
T1=np.nonzero(nu==1)[0]; T2=np.nonzero(nu==2)[0]
print("counts",np.bincount(nu))
Lq=np.zeros((n,n),dtype=bool)
for t in range(n): Lq[t,(Dq+t)%n]=True
best=None
for u in range(1,n):
    if gcd(u,n)!=1: continue
    S=np.zeros(n,dtype=bool); S[(u*T1)%n]=True
    mx=(Lq[:,S]).sum(1).max()
    if mx<=2:
        # check internal/external: T2 points should be on no tangent line
        I=np.zeros(n,dtype=bool); I[(u*T2)%n]=True
        inter=(Lq[:,S]).sum(1)
        tang=np.nonzero(inter==1)[0]
        # points on tangents
        ontang=Lq[tang].sum(0)
        print("u",u,"oval; T2 points on tangents:",ontang[I].max(),"  ext(nu=0) points on tangents min:",ontang[~I & ~S].min())
        break
else: print("no multiplier makes T1 an arc")
