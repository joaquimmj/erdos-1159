# Pencil foliations: check (A)-prediction chi = 1+(p-1)g against p_g via Jacobi multipliers (memo criterion)
import sys,random
from core import *
from pcl import add
def rpoly(deg,p,rnd,homog_only=False):
    return {(i,j):rnd.randrange(p) for i in range(deg+1) for j in range(deg+1-i)}
def pg_of(v1,v2,p,d):
    E=(p-1)*(d-1)-3
    dv=add(dT(v1,p),dm(v2,p),p)
    mons=[(i,j) for i in range(E+1) for j in range(E+1-i)]
    outm=[(i,j) for i in range(E+d+1) for j in range(E+d+1-i)]
    oi={m:k for k,m in enumerate(outm)}
    M=flint.nmod_mat(len(outm),len(mons),p)
    for c,(i,j) in enumerate(mons):
        if i:
            for (a,b),kc in v1.items(): r=oi[(i-1+a,j+b)]; M[r,c]=(int(M[r,c])+i*kc)%p
        if j:
            for (a,b),gc in v2.items(): r=oi[(i+a,j-1+b)]; M[r,c]=(int(M[r,c])+j*gc)%p
        for (a,b),dc in dv.items(): r=oi[(i+a,j+b)]; M[r,c]=(int(M[r,c])+dc)%p
    return len(mons)-M.rank()
def pencil_field(p,e,seed):
    rnd=random.Random(seed)
    C1=rpoly(e,p,rnd)
    C2=rpoly(e-1,p,rnd)   # member Z*C2 : line at infinity is a fibre component
    # first integral R=C1/C2 (affine, since Z=1); v = C2*grad^perp C1 - C1*grad^perp C2 ; need  v(R)=0:
    # v=( C1*dm(C2)-C2*dm(C1) , C2*dT(C1)-C1*dT(C2) ) -> v(C1)C2 - C1 v(C2)=0
    neg=lambda A:{k:(-c)%p for k,c in A.items()}
    v1=add(bmul(C1,dm(C2,p),p),neg(bmul(C2,dm(C1,p),p)),p)
    v2=add(bmul(C2,dT(C1,p),p),neg(bmul(C1,dT(C2,p),p)),p)
    d=max(i+j for (i,j) in list(v1)+list(v2))
    return v1,v2,d
if __name__=="__main__":
    for p,e in [(7,3),(11,3),(11,4),(13,4),(13,5)]:
        v1,v2,d=pencil_field(p,e,1)
        g=(e-1)*(e-2)//2
        print(p,e,'d',d,'expected d',2*e-2,'pg',pg_of(v1,v2,p,d),'predicted (p-1)g',(p-1)*g)
