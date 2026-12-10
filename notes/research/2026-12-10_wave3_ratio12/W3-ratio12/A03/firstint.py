import json,sys
import numpy as np
from pgp import *
from redei import *
from foliation import div_mpm
def rank_mod(M,p):
    M=M.copy()%p; r=0; rows,cols=M.shape; piv=[]
    for c in range(cols):
        pr=None
        for i in range(r,rows):
            if M[i,c]: pr=i;break
        if pr is None: continue
        M[[r,pr]]=M[[pr,r]]; inv=pow(int(M[r,c]),p-2,p); M[r]=(M[r]*inv)%p
        for i in range(rows):
            if i!=r and M[i,c]: M[i]=(M[i]-M[i,c]*M[r])%p
        piv.append(c); r+=1
        if r==rows: break
    return r,M[:r],piv
def nullspace(M,p):
    r,R,piv=rank_mod(M,p); cols=M.shape[1]; free=[c for c in range(cols) if c not in piv]
    basis=[]
    for f in free:
        v=np.zeros(cols,dtype=np.int64); v[f]=1
        for i,pc in enumerate(piv): v[pc]=(-R[i,f])%p
        basis.append(v)
    return basis
def setup(S,p,P,Lines):
    ld=loads(S,Lines)
    for Qi in S:
        tls=[li for li,L in enumerate(Lines) if ld[li]==1 and Qi in L]
        if tls: break
    aff=normalize(S,P,Lines,p,Qi,tls[0])
    H=H_of(aff,p); G,R=divTpT(H,p); K=div_mpm(R,p)
    return aff,G,K
def first_integrals(G,K,p,Dg):
    mons=[(i,j) for i in range(Dg+1) for j in range(Dg+1-i) if not (i%p==0 and j%p==0)]
    d=max(i+j for (i,j) in G)
    outm=[(i,j) for i in range(Dg+d+1) for j in range(Dg+d+1-i)]
    oi={m:k for k,m in enumerate(outm)}
    M=np.zeros((len(outm),len(mons)),dtype=np.int64)
    # v = -K dT + G dm
    for c,(i,j) in enumerate(mons):
        if i>0:
            for (a,b),kc in K.items(): M[oi[(i-1+a,j+b)],c]=(M[oi[(i-1+a,j+b)],c]-i*kc)%p
        if j>0:
            for (a,b),gc in G.items(): M[oi[(i+a,j-1+b)],c]=(M[oi[(i+a,j-1+b)],c]+j*gc)%p
    ns=nullspace(M,p)
    return [ {mons[k]:int(v[k]) for k in range(len(mons)) if v[k]} for v in ns]
if __name__=="__main__":
    p=int(sys.argv[1]); P,idx,Lines=build(p); S=json.load(open(sys.argv[2]))[int(sys.argv[3])]
    aff,G,K=setup(S,p,P,Lines)
    print("s",len(S),"d",max(i+j for (i,j) in G))
    for Dg in range(1,int(sys.argv[4])+1):
        fi=first_integrals(G,K,p,Dg)
        if fi: print("deg",Dg,"dim",len(fi)); print(fi[0]); break
