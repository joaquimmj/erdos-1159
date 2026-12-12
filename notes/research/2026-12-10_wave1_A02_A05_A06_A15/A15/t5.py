from t4 import *
import numpy as np
def poly_integrals(P1,P2,p,Dmax):
    # find polynomials g of degree<=D with theta(g)=0, not in F_p[x^p,y^p]; report smallest D
    c1=P1.as_dict(); c2=P2.as_dict()
    for D in range(1,Dmax+1):
        mons=[(i,j) for i in range(D+1) for j in range(D+1-i) if not (i%p==0 and j%p==0)]
        idx={}
        cols=[]
        for (i,j) in mons:
            out={}
            # theta(x^i y^j)= i x^{i-1}y^j P1 + j x^i y^{j-1} P2
            if i%p:
                for (a,b),c in c1.items():
                    k=(a+i-1,b+j); out[k]=(out.get(k,0)+i*c)%p
            if j%p:
                for (a,b),c in c2.items():
                    k=(a+i,b+j-1); out[k]=(out.get(k,0)+j*c)%p
            cols.append(out)
            for k in out: 
                if k not in idx: idx[k]=len(idx)
        M=np.zeros((len(idx),len(mons)),dtype=np.int64)
        for c,out in enumerate(cols):
            for k,val in out.items(): M[idx[k],c]=val
        B,rank=nullspace_mod(M,p)
        if B:
            return D,len(B),[{mons[t]:int(b[t]) for t in range(len(mons)) if b[t]} for b in B[:2]]
    return None
if __name__=="__main__":
    for fn,p in [('/home/user/erdos-1159/results/q11_cap4.txt',11),('/home/user/erdos-1159/results/q13_cap5_illes_pisinger24.txt',13)]:
        S=[norm(s,p) for s in read(fn)]
        comps,om,d=theta_of(S,p)
        P1,P2=affine_field(comps,p)
        r=poly_integrals(P1,P2,p,3*p)
        print(fn.split('/')[-1],'min degree nontrivial polynomial integral',r[0] if r else None, r[1] if r else None)
        if r: print(r[2][0])
