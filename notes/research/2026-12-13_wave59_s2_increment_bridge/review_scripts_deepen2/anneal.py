import numpy as np, random, math, sys
from gf import make_field, plane
def incidence(q,add,mul):
    P=plane(q); N=len(P)
    inc=[[] for _ in range(N)]
    for j,l in enumerate(P):
        d=add[add[mul[l[0],P[:,0]],mul[l[1],P[:,1]]],mul[l[2],P[:,2]]]
        for i in np.where(d==0)[0]: inc[i].append(j)
    return N,inc
def run(p,r,C,iters,seed):
    q,add,mul=make_field(p,r); N,inc=incidence(q,add,mul)
    rng=random.Random(seed); S=[0]*N; L=[0]*N
    def cost_delta(i):
        s=1-2*S[i]; d=0
        for j in inc[i]:
            a=L[j]; b=a+s
            d+= (b==0)-(a==0) + 3*(max(b-C,0)-max(a-C,0))
        return d
    cost=N; best=None
    T=2.0
    for it in range(iters):
        i=rng.randrange(N); d=cost_delta(i)
        if d<=0 or rng.random()<math.exp(-d/T):
            s=1-2*S[i]; S[i]^=1
            for j in inc[i]: L[j]+=s
            cost+=d
        T=max(0.05,2.0*(1-it/iters))
        if max(L)<=C:
            sk=sum(1 for x in L if x==0)
            if best is None or sk<best: best=sk
    return best
p,r,C,iters=map(int,sys.argv[1:5])
print(p**r,C,[run(p,r,C,iters,s) for s in range(3)])
