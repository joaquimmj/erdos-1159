import numpy as np, sys
from math import comb
def inc(p):
    pts=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    A=np.array(pts); return ((A@A.T)%p==0).astype(np.int64)
bad=0; n=0
for p,f in ((7,'q7c4.txt'),(11,'q11c4.txt')):
    M=inc(p); N=len(M); q=p
    for line in open(f):
        v=list(map(int,line.split())); s=v[0]; S=np.zeros(N,int); S[v[1:]]=1
        load=M@S; t=[int((load==i).sum()) for i in range(5)]
        # mod-3 lemma
        X=s*(q+1)-N
        ok = (t[2]-comb(s,2))%3==0 and (t[3]-2*(X-comb(s,2)))%3==0
        # tangent-defect identity at every point
        b=[M.T@(load==i).astype(int) for i in range(5)]
        lhs=3*b[1]; rhs=np.where(S==1, 3*q+4-s, 4*q+4-s)-2*b[2]-b[3]
        ok = ok and np.array_equal(lhs,rhs)
        n+=1; bad+= not ok
print(n,'sets checked; failures',bad)
