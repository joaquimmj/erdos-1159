import sys; sys.path.insert(0,'..')
import numpy as np, groups3 as G
from v import check
from stab import norm
def allpts(p): return [(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
for p in (43,71,113,127,197,211):
    grp=[np.array(g,dtype=np.int64) for g in G.klein(p)]
    P=np.array(allpts(p),dtype=np.int64).T
    # normalize images
    idx={t:i for i,t in enumerate(allpts(p))}
    imgs=[]
    for g in grp:
        Q=(g@P)%p; imgs.append([idx[norm(Q[:,j].tolist(),p)] for j in range(Q.shape[1])])
    imgs=np.array(imgs)
    seen=np.zeros(P.shape[1],bool); orb={}
    for j in range(P.shape[1]):
        if seen[j]: continue
        o=set(imgs[:,j].tolist()); seen[list(o)]=True
        orb.setdefault(len(o),[]).append(sorted(o))
    sz={k:len(v) for k,v in orb.items() if k<168}
    if all(len(orb.get(k,[]))==1 for k in (21,24,56)):
        S=[allpts(p)[i] for k in (21,24,56) for i in orb[k][0]]
        r=check(p,np.array(S)); print(p,'small orbits',sz,'m',r['m'],'E',r['E'],'blocking',r['blocking'],'cap',r['cap'])
    else: print(p,'ambiguous',sz)
