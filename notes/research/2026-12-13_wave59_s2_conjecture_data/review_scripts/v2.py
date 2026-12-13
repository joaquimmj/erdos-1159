import numpy as np
W={17:[[0,1],[0,1],[0,5],[4,5],[4,7],[3,8],[0,12],[12,15],[1,4],[13,16],[2,5],[10,12],[0,9],[15,16],[11,12],[6,9],[14,16]],
19:[[0,1],[0,3],[2,9],[2,4],[11,17],[10,15],[11,12],[2,6],[17,18],[7,8],[13,14],[3,4],[12,16],[13,18],[0,4],[8,11],[5,17],[14,16],[17,18]]}
for p,cols in W.items():
    c=np.array(cols)
    N=1<<p
    bits=((np.arange(N)[:,None]>>np.arange(p)[None,:])&1)
    h=np.where(bits==1,c[:,1][None,:],c[:,0][None,:])
    cnt=np.zeros(N,dtype=np.int32)
    xs=np.arange(p)
    for m in range(p):
        v=(h-m*xs[None,:])%p
        s=np.sort(v,axis=1)
        bij=np.all(s==xs[None,:],axis=1)
        cnt+=bij
    print(p,"brute max |D_h| =",cnt.max())
