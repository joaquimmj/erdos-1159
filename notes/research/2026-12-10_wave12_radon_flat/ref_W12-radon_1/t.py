import numpy as np
def pg2(p):
    pts=[]
    for a in range(p):
        for b in range(p): pts.append((1,a,b))
    for b in range(p): pts.append((0,1,b))
    pts.append((0,0,1))
    A=np.array([[1 if (l[0]*x[0]+l[1]*x[1]+l[2]*x[2])%p==0 else 0 for x in pts] for l in pts])
    return A
for p in [5,7,11,13]:
    A=pg2(p); n=len(A)
    # f = 1 + (p-1)*[L through point 0]
    f=1+(p-1)*A[:,0]
    C=f.max(); assert (C-1)*(p+1)<p*p, (p,C)
    g=A.T@f
    vals=sorted(set(g)); res=sorted(set(g%(p*p)))
    # check A^{-1}
    Ai=((p+1)*A.T-np.ones((n,n)))/(p*(p+1)); assert np.allclose(Ai@A,np.eye(n))
    # is f = A 1_T + lam for some 0/1 T? solve
    x=Ai@f
    print(p,"C=",C,"range",f.min(),f.max(),"A^T f vals",vals,"mod p^2",res,"A^-1 f distinct",sorted(set(np.round(x,4))))
