import sys; sys.path.insert(0,'.')
from mypg import *
from fractions import Fraction as Fr
S_all, pl = sets()
for lab,q,S in S_all:
    G=pl(q); x=G.loads(S); s=len(S); C=x.max()
    t=[int((x==j).sum()) for j in range(C+1)]
    T=s-q-1; tf=-(-T//3)
    U=int((x>=2).sum())
    # identity check 3|U| = T(q+1)+q+2t2+t3 (cap 4 only)
    idt = (3*U == T*(q+1)+q+2*t[2]+(t[3] if C>=3 else 0)) if C==4 else None
    B=min(Fr(2*tf+1,2)*(q+1),(tf+1)*q)
    print(lab,q,'s',s,'min',x.min(),'max',C,'2p',2*q,'|U|',U,'Ball',float(B) if C==4 else '-', 'identity',idt, 'D',t[2]+t[3])
