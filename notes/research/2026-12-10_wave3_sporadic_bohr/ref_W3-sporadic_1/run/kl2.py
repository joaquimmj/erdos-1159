import sys; sys.path.insert(0,'..')
import numpy as np, groups3 as G
from v import check
def allpts(p): return np.array([(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)],dtype=np.int64)
def nidx(Q,p):
    # Q: 3xN ; normalize and return index
    x,y,z=Q
    out=np.empty(Q.shape[1],dtype=np.int64)
    m=z!=0; iz=np.array([pow(int(v),p-2,p) if v else 0 for v in range(p)],dtype=np.int64)
    out[m]=((x[m]*iz[z[m]])%p)*p+(y[m]*iz[z[m]])%p
    m2=(~m)&(y!=0); out[m2]=p*p+(x[m2]*iz[y[m2]])%p
    m3=(~m)&(y==0); out[m3]=p*p+p
    return out
for p in [int(a) for a in sys.argv[1:]]:
    grp=[np.array(g,dtype=np.int64) for g in G.klein(p)]
    P=allpts(p).T
    imgs=np.array([nidx((g@P)%p,p).astype(np.int32) for g in grp])
    N=P.shape[1]; seen=np.zeros(N,bool); orb={}
    # orbit sizes via number of distinct images per column
    srt=np.sort(imgs,axis=0); sizes=1+(np.diff(srt,axis=0)!=0).sum(0)
    small={}
    for j in np.where(sizes<168)[0]:
        small.setdefault(int(sizes[j]),set()).add(int(j))
    info={k:len(v)//k for k,v in small.items()}
    if all(info.get(k)==1 for k in (21,24,56)):
        S=allpts(p)[sorted(small[21]|small[24]|small[56])]
        r=check(p,S); print(p,info,'E',r['E'],'blocking',r['blocking'],'cap',r['cap'],'spec',r['spec'] if p<300 else '',flush=True)
    else: print(p,info)
