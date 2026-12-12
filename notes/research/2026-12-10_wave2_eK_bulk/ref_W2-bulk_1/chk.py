import numpy as np, itertools, math, sys
rng=np.random.default_rng(1)
def plane(p):
    pts=[]
    for x in range(p):
        for y in range(p): pts.append((x,y,1))
    for x in range(p): pts.append((x,1,0))
    pts.append((1,0,0))
    P=np.array(pts)
    inc=(P@P.T)%p==0  # lines indexed same as points (dual)
    idx={}
    for i,v in enumerate(pts): idx[v]=i
    return P,inc,idx
def norm(v,p):
    v=[int(a)%p for a in v]
    for k in (2,1,0):
        if v[k]:
            i=pow(v[k],p-2,p); return tuple((a*i)%p for a in v)
def randg(p):
    while True:
        A=rng.integers(0,p,(3,3))
        if round(np.linalg.det(A))%p: return A
def img(A,S,P,idx,p):
    return [idx[norm(A@P[s],p)] for s in S]
p=int(sys.argv[1]); P,inc,idx=plane(p); N=len(P)
inc=inc.astype(np.int32)
# arbitrary pieces
n=int(sys.argv[2]); K=int(sys.argv[3]); T=int(sys.argv[4])
pieces=[list(rng.choice(N,size=rng.integers(1,p+2),replace=False)) for _ in range(n)]
etas=[];hs=[]
for A in pieces:
    v=np.zeros(N,int); v[A]=1; h=inc@v; hs.append(h); etas.append(np.mean(h==0))
EZ=N*np.prod(etas)
# exact P(sum X_i>=K+1) by convolution
dist=np.array([1.0])
for h in hs:
    d=np.bincount(h)/N; dist=np.convolve(dist,d)
EW=N*dist[K+1:].sum()
Zs=[];Ws=[];Os=[]
for t in range(T):
    S=np.zeros(N,int); tot=np.zeros(N,int)
    for A in pieces:
        g=randg(p); B=img(g,A,P,idx,p)
        v=np.zeros(N,int); v[B]=1; tot+=inc@v; S[B]=1
    L=inc@S
    Zs.append((L==0).sum()); Ws.append((tot>=K+1).sum()); Os.append((L>=K+1).sum())
Zs=np.array(Zs);Ws=np.array(Ws);Os=np.array(Os)
print("p",p,"etas",np.round(etas,3))
print("EZ pred %.3f sim %.3f VarZ %.3f"%(EZ,Zs.mean(),Zs.var()))
print("EW pred %.3f sim %.3f VarW %.3f"%(EW,Ws.mean(),Ws.var()))
print("E[W-Over] %.3f bound %.3f"%((Ws-Os).mean(), math.comb(K+1,2)/(p+1)*EW))
