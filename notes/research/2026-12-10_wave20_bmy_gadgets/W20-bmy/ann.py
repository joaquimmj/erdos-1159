import sys, random, math, json, numpy as np
from tool import plane
def anneal(p,cap,seed,size,iters,wz=1.0):
    P,I,L=plane(p); N=len(P); rnd=random.Random(seed)
    ptl=[np.nonzero(I[:,x])[0].tolist() for x in range(N)]
    x=[0]*N
    for i in rnd.sample(range(N),size): x[i]=1
    ld=I[:,np.array(x,bool)].sum(1).tolist()
    def pen(k): return (wz if k==0 else 0)+(3*(k-cap) if k>cap else 0)
    E=sum(pen(k) for k in ld); best=(E,[i for i in range(N) if x[i]])
    for it in range(iters):
        T=max(0.03,0.8*(1-it/iters))
        # swap move keeps size
        i=rnd.randrange(N)
        while x[i]: i=rnd.randrange(N)
        j=rnd.randrange(N)
        while not x[j]: j=rnd.randrange(N)
        dE=0
        li=ptl[i]; lj=ptl[j]; si=set(li); sj=set(lj)
        for l in li:
            if l in sj: continue
            dE+=pen(ld[l]+1)-pen(ld[l])
        for l in lj:
            if l in si: continue
            dE+=pen(ld[l]-1)-pen(ld[l])
        if dE<=0 or rnd.random()<math.exp(-dE/T):
            x[i]=1;x[j]=0
            for l in li: ld[l]+=1
            for l in lj: ld[l]-=1
            E+=dE
            if E<best[0]: best=(E,[k for k in range(N) if x[k]])
            if E==0: break
    return best
if __name__=='__main__':
    p,cap,lo,hi,reps,iters=map(int,sys.argv[1:7]); out=[]
    for r in range(reps):
        size=random.Random(r).randint(lo,hi)
        E,S=anneal(p,cap,1000*p+r,size,iters)
        out.append(S); print(r,size,E,flush=True)
    json.dump(out,open(f'ann_p{p}_c{cap}.json','w'))
