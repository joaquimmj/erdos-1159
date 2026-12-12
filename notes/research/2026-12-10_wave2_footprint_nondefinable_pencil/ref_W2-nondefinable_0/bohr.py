import numpy as np, itertools, random
def test(p,G,dl):
    X,Y=np.meshgrid(np.arange(p),np.arange(p),indexing='ij')
    B=np.ones((p,p),bool)
    for a,b in G:
        v=(a*X+b*Y)%p; d=np.minimum(v,p-v)/p; B&=(d<=dl)
    dirs=set()
    for a,b in G:  # level lines a x + b y = c have direction (b,-a)
        dirs.add((b%p,(-a)%p) if b%p else (0,1))
    # normalize dir: slope m or vertical
    inf=set()
    for a,b in G:
        inf.add('v' if b%p==0 else (-a*pow(b,-1,p))%p)
    mx=0;mn=10**9
    # nonvertical lines y = m x + c
    for m in range(p):
        for c in range(p):
            k=int(B[np.arange(p),(m*np.arange(p)+c)%p].sum())+(m in inf)
            mx=max(mx,k);mn=min(mn,k)
    for c in range(p):
        k=int(B[c,:].sum())+('v' in inf); mx=max(mx,k);mn=min(mn,k)
    k=len(inf); mx=max(mx,k);mn=min(mn,k)
    return mn,mx,int(B.sum())
random.seed(1)
p=101
best=None
for trial in range(300):
    G=[(random.randrange(p),random.randrange(1,p)) for _ in range(3)]
    for dl in [0.12,0.15,0.18,0.22,0.26]:
        mn,mx,sz=test(p,G,dl)
        if mn>=1 and (best is None or mx<best[0]): best=(mx,G,dl,sz)
print(best)
