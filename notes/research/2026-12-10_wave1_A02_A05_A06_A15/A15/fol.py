"""Foliation / logarithmic derivation of degree d=n-p-1 for a blocking set S in PG(2,p).
Dual plane: arrangement of lines P* (P in S). theta=(A,B,C) homogeneous degree d with
P.theta(z)=0 for all z in P*  (all P in S). Modulo Euler multiples z*G."""
import sys, itertools, json
import numpy as np

def pts(p):
    out=[]
    for x in range(p):
        for y in range(p): out.append((x,y,1))
    for x in range(p): out.append((x,1,0))
    out.append((1,0,0))
    return out

def norm(v,p):
    v=[t%p for t in v]
    for i in (2,1,0):
        if v[i]:
            inv=pow(v[i],p-2,p); return tuple((t*inv)%p for t in v)
    raise ValueError

def loads(S,p):
    P=pts(p)
    res={}
    for l in P:
        res[l]=sum(1 for s in S if (s[0]*l[0]+s[1]*l[1]+s[2]*l[2])%p==0)
    return res

def minimalize(S,p):
    S=list(S)
    changed=True
    while changed:
        changed=False
        L=loads(S,p)
        for s in S:
            ok=all(L[l]>=2 for l in L if (s[0]*l[0]+s[1]*l[1]+s[2]*l[2])%p==0)
            if ok:
                S.remove(s); changed=True; break
    return S

def monos(d):
    return [(i,j,d-i-j) for i in range(d+1) for j in range(d+1-i)]

def nullspace_mod(M,p):
    M=M.copy()%p
    r,c=M.shape
    piv=[];row=0
    for col in range(c):
        if row>=r: break
        nz=np.nonzero(M[row:,col])[0]
        if len(nz)==0: continue
        k=row+nz[0]
        M[[row,k]]=M[[k,row]]
        inv=pow(int(M[row,col]),p-2,p)
        M[row]=(M[row]*inv)%p
        for i in range(r):
            if i!=row and M[i,col]:
                M[i]=(M[i]-M[i,col]*M[row])%p
        piv.append(col); row+=1
    free=[j for j in range(c) if j not in piv]
    basis=[]
    for f in free:
        v=np.zeros(c,dtype=np.int64); v[f]=1
        for i,pc in enumerate(piv):
            v[pc]=(-M[i,f])%p
        basis.append(v)
    return basis, len(piv)

def log_derivations(S,p,d):
    ms=monos(d); m=len(ms)
    rows=[]
    P=pts(p)
    for s in S:
        for z in P:
            if (s[0]*z[0]+s[1]*z[1]+s[2]*z[2])%p: continue
            mv=[ (pow(z[0],a,p)*pow(z[1],b,p)*pow(z[2],c,p))%p for (a,b,c) in ms]
            row=np.zeros(3*m,dtype=np.int64)
            for k in range(3):
                row[k*m:(k+1)*m]=[(s[k]*t)%p for t in mv]
            rows.append(row)
    M=np.array(rows,dtype=np.int64)
    basis,rank=nullspace_mod(M,p)
    return basis,ms

if __name__=="__main__":
    pass
