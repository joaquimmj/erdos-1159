import numpy as np, json
from config import *
L=np.load('klein_L.npy'); V=np.load('klein_V.npy'); top=json.load(open('klein_conics.json'))
mx=max(x[0] for x in top if x[2]==3); rich=[t for t in top if t[2]==3 and t[0]==mx]
Vn=V/np.linalg.norm(V,axis=1)[:,None]
def mono(P): x,y,z=P[...,0],P[...,1],P[...,2]; return np.stack([x*x,y*y,z*z,x*y,y*z,x*z],-1)
Ms=[]
for t in rich:
    u,s,vh=np.linalg.svd(mono(Vn[t[3][:5]])); Ms.append(conic_mat(vh[5].conj()))
from collections import Counter
for K in [0,1,2,21]:
    deg,S=build(L,Ms[:K])
    print("K conics",K,"points by (lines,conics):",sorted(Counter((sum(1 for a in s if deg[a]==1),sum(1 for a in s if deg[a]==2)) for s in S).items()))
    best=None
    for a in np.linspace(0,1,101):
        for c in np.linspace(0,1,101) if K else [0]:
            w=[a]*len(L)+[c]*K; g=G_eval(deg,S,w)
            if best is None or g<best[0]: best=(g,a,c)
    print("   min G over a,c in [0,1]:",best)
    if K:
        for a in [0.5,2/3,0.75,0.9]:
            print("   a=%.3f"%a,[round(G_eval(deg,S,[a]*21+[c]*K),4) for c in [0,0.01,0.05,0.1,0.2]])
