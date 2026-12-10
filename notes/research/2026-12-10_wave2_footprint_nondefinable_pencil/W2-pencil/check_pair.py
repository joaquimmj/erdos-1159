import numpy as np
from plane import incid, index_of
from scipy.optimize import minimize_scalar
th=1.0
for p in [7,11,13]:
    P,L=incid(p); N=len(P)
    Y=np.array([(t,pow(t,3,p),1) for t in range(p)]+[(0,1,0)]); yi=index_of(Y,p)
    ind=np.zeros(N,int); ind[yi]=1; x=ind[L].sum(1)
    # point-line incidence matrix
    M=np.zeros((N,N),int)
    for l in range(N): M[l,L[l]]=1
    inter=M@M.T  # lines share exactly one point
    assert np.all(inter[~np.eye(N,dtype=bool)]==1)
    tot=0.0
    for m in range(N):
        Ym=set(L[m][ind[L[m]]==1])
        for l in range(N):
            if l==m: continue
            Pt=set(L[m])&set(L[l]); 
            if Ym<=Pt: tot+=np.exp(th*x[l])
    avg=tot/(N*(N-1))
    t=np.bincount(x,minlength=4)/N; E=np.dot(t,np.exp(th*np.arange(4)))
    bound=t[0]*E*N/(N-1)+t[1]*p*np.exp(3*th)/(N-1)
    print(p,avg,bound,t[0]*E)
