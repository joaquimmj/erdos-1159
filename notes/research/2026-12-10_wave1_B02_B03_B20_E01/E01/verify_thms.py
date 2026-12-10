import json, random, numpy as np
from geom import pg
from pg import index_of
D='/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/data/best_sets/'
rng=random.Random(1)
def randg(p):
    while True:
        M=np.array([[rng.randrange(p) for _ in range(3)] for _ in range(3)],dtype=np.int64)
        if round(np.linalg.det(M))%p: return M
def image(S,M,C,p): return {index_of(M@C[x],p) for x in S}
def loads(T,L): return [len(T&set(l)) for l in L]
for p in [11,17,19,29,31]:
    d=json.load(open(D+f'best_p{p}.json')); S=set(d['points']); N,C,L=pg(p)
    cap=max(loads(S,L))
    # Thm A: AG <= PG+2 via tangent line + conic.  Find tangent line l, point P.
    ld=loads(S,L); i=ld.index(1); linf=set(L[i]); P=(S&linf).pop()
    # conic through P tangent to linf: build by projectivity: standard conic y^2=xz with P0=(0,0,1)?? simpler: search over conics xz=y^2 images
    base=[index_of((t*t%p,t,1),p) for t in range(p)]+[index_of((1,0,0),p)]
    # tangent to conic xz=y^2 at (1,0,0) is line z=0 ; find M mapping (1,0,0)->P and line z=0 -> linf by random search
    found=None
    for _ in range(200000):
        M=randg(p)
        if index_of(M@np.array([1,0,0]),p)!=P: continue
        img=[index_of(M@C[x],p) for x in base]
        tl={index_of(M@np.array(v),p) for v in [(1,0,0),(0,1,0),(1,1,0)]}
        if tl<=linf: found=img; break
    if found is None: print(p,'no conic found'); continue
    T=(S-{P})|(set(found)-{P})
    A=[l for l in L if set(l)!=linf]
    la=[len(T&set(l)) for l in A]
    print(f'p={p} PG cap {cap}: AG set avoids linf {len(T&linf)==0}, min load {min(la)}, max load {max(la)}')
    # Thm B: random X with line loads <=K; r=2 copies
    K=3
    for trial in range(3):
        X=set()
        pts=list(range(N)); rng.shuffle(pts)
        cnt=[0]*N
        lines_of=[[] for _ in range(N)]
        for j,l in enumerate(L):
            for x in l: lines_of[x].append(j)
        for x in pts:
            if all(cnt[j]<K for j in lines_of[x]):
                X.add(x)
                for j in lines_of[x]: cnt[j]+=1
        T1=image(S,randg(p),C,p); T2=image(S,randg(p),C,p)
        b1=sum(1 for l in L if not (T1&set(l))-X)
        b2=sum(1 for l in L if not ((T1|T2)&set(l))-X)
        print(f'   |X|={len(X)} K={K}: bad lines 1 copy {b1} (bound {N*K/(p+1):.0f}), 2 copies {b2} (bound {N*K*K/(p+1)**2:.1f})')
