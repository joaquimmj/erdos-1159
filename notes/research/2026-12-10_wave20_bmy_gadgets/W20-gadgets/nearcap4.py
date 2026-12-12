# local search for near-cap-4 partial blocking sets: all lines <=4, few uncovered lines
import sys,random,numpy as np
from mat import norm
p=int(sys.argv[1]); s=int(sys.argv[2]); iters=int(sys.argv[3]); seed=int(sys.argv[4])
rng=random.Random(seed)
P=[(1,0,0)]+[(a,1,0) for a in range(p)]+[(a,b,1) for a in range(p) for b in range(p)]
N=len(P)
inc=np.zeros((N,N),dtype=np.int8)
for i,x in enumerate(P):
    for j,l in enumerate(P):
        if (x[0]*l[0]+x[1]*l[1]+x[2]*l[2])%p==0: inc[i,j]=1
thru=[np.nonzero(inc[i])[0] for i in range(N)]
inS=np.zeros(N,bool); S=rng.sample(range(N),s)
inS[S]=True
load=inc[inS].sum(0).astype(int)
def cost_l(c): return (c==0)*1+np.maximum(c-4,0)*3
cur=cost_l(load).sum()
best=(cur,inS.copy())
T=0.6
for it in range(iters):
    a=rng.choice(np.nonzero(inS)[0]); b=rng.choice(np.nonzero(~inS)[0])
    la=thru[a]; lb=thru[b]
    old=cost_l(load[la]).sum()+cost_l(load[lb]).sum()
    load[la]-=1; load[lb]+=1
    new=cost_l(load[la]).sum()+cost_l(load[lb]).sum()
    # lines through both counted twice; acceptable approx corrected by recompute below
    d=new-old
    if d<=0 or rng.random()<np.exp(-d/T):
        inS[a]=False; inS[b]=True; cur=cost_l(load).sum()
        if cur<best[0]: best=(cur,inS.copy())
    else:
        load[la]+=1; load[lb]-=1
    T=max(0.05,T*0.99995)
c,bS=best
ld=inc[bS].sum(0)
print('# p',p,'s',s,'uncovered',int((ld==0).sum()),'over4',int((ld>4).sum()))
for i in np.nonzero(bS)[0]: print(*P[i])
