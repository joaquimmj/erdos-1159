import sys; sys.path.insert(0,'.')
from mypg import *
import numpy as np
S_all,pl=sets()
for lab,q,S in S_all:
    if q in (9,27): continue
    G=pl(q); p=q; x=G.loads(S); C=int(x.max()); I=G.I.astype(np.int64); N=G.N
    res=[]
    lams={'2v2+v3':{2:2,3:1}}
    for j in range(2,C): lams[f'e{j}']={j:1}
    lams['lin']={j:(j-1) for j in range(2,C)}
    for nm,lam in lams.items():
        w=np.array([lam.get(int(v),0)%p for v in x])
        val=(w@I)%p; used=w!=0
        union=int((I[used].sum(0)>0).sum()); wt=int((val!=0).sum())
        res.append((nm,int(used.sum()),wt,union,round(wt/N,3)))
    print(lab,p,'N',N,'4p-22',4*p-22,res)
# Prop A4 bound n(p+2-n) check by random line subsets
import random
random.seed(3)
for p in (7,11,13):
    G=pl(p); I=G.I.astype(np.int64)
    worst=10**9
    for _ in range(3000):
        n=random.randint(4,p-2); L=random.sample(range(G.N),n)
        lam=np.zeros(G.N,dtype=np.int64); lam[L]=[random.randint(1,p-1) for _ in L]
        wt=int(((lam@I)%p!=0).sum()); worst=min(worst,wt-n*(p+2-n))
    print('PropA4 p',p,'min(wt - n(p+2-n)) over random tests',worst, '(>=0 expected)')
