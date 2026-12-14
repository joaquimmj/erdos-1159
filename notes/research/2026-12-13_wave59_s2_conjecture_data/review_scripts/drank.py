import numpy as np, itertools, sys
def rank_modp(M,p):
    M=M.copy()%p; n,r,c=M.shape; rk=np.zeros(n,int); row=np.zeros(n,int)
    inv=np.array([0]+[pow(i,p-2,p) for i in range(1,p)])
    ar=np.arange(n)
    for col in range(c):
        # find pivot at rows >= row
        cand=(M[:,:,col]!=0)&(np.arange(r)[None,:]>=row[:,None])
        has=cand.any(1); piv=np.argmax(cand,1)
        idx=ar[has]; pr=piv[has]; rr=row[has]
        # swap
        tmp=M[idx,pr].copy(); M[idx,pr]=M[idx,rr]; M[idx,rr]=tmp
        pv=M[idx,rr,col]; M[idx,rr]=(M[idx,rr]*inv[pv][:,None])%p
        fac=M[idx,:,col].copy(); fac[np.arange(len(idx)),rr]=0
        M[idx]=(M[idx]-fac[:,:,None]*M[idx,rr][:,None,:])%p
        row[has]+=1
    return row
eps=np.array(list(itertools.product([0,1],repeat=3)))
E=np.hstack([np.ones((8,1),int),eps])  # 8x4
def build(X,p):
    n=len(X); M=np.zeros((n,8,8),np.int64)
    M[:,:,:4]=X[:,:,None]*E[None]; M[:,:,4:]=E[None]
    return M%p
p=int(sys.argv[1]); mode=sys.argv[2]
from collections import Counter
cnt=Counter()
def face(X):
    out=np.zeros(len(X),bool)
    for i in range(3):
        fl=[int(''.join(map(str,e^np.eye(3,dtype=int)[i])),2) for e in eps]
        out|=(X==X[:,fl]).all(1)
    return out
if mode=='all':
    allX=np.array(list(itertools.product(range(p),repeat=8)))
    for s in range(0,len(allX),200000):
        X=allX[s:s+200000]; d=8-rank_modp(build(X,p),p); fc=face(X)
        for dd in range(5):
            cnt[(dd,'face')]+=int(((d==dd)&fc).sum()); cnt[(dd,'other')]+=int(((d==dd)&~fc).sum())
    print(p,dict(cnt)); d2o=cnt[(2,'other')]; print('d2 other / p^5 =',d2o/p**5, ' d1/p^7=',(cnt[(1,'face')]+cnt[(1,'other')])/p**7)
else:
    rng=np.random.default_rng(5); N=int(mode); tot=0
    for s in range(0,N,200000):
        X=rng.integers(0,p,(200000,8)); d=8-rank_modp(build(X,p),p); fc=face(X)
        for dd in range(5):
            cnt[(dd,'face')]+=int(((d==dd)&fc).sum()); cnt[(dd,'other')]+=int(((d==dd)&~fc).sum())
        tot+=len(X)
    print(p,dict(cnt)); print('est d2other/p^5=',cnt[(2,'other')]/tot*p**8/p**5,' d1/p^7=',(cnt[(1,'face')]+cnt[(1,'other')])/tot*p)
