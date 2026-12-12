import numpy as np
class Plane:
    def __init__(s,p):
        s.p=p
        X,Y=np.meshgrid(np.arange(p),np.arange(p),indexing='ij')
        s.X=X.ravel(); s.Y=Y.ravel()
        # lineid[d] for d<p: (y - d x) mod p ; d=p: x
        s.lid=np.empty((p+1,p*p),dtype=np.int32)
        for d in range(p): s.lid[d]=(s.Y-d*s.X)%p
        s.lid[p]=s.X
        # points of line (d,c)
        xs=np.arange(p)
        s.xs=xs
    def linepts(s,d,c):
        p=s.p; xs=s.xs
        if d<p: return xs*p+((d*xs+c)%p)
        return c*p+xs
    def loads(s,mask,inf):
        p=s.p
        L=np.empty((p+1,p),dtype=np.int32)
        idx=np.nonzero(mask)[0]
        for d in range(p+1):
            L[d]=np.bincount(s.lid[d][idx],minlength=p)
        for d in inf: L[d]+=1
        return L
    def rho(s,G):
        p=s.p; R=np.zeros(p*p,dtype=np.int32)
        for a,b in G:
            v=(a*s.X+b*s.Y)%p; R=np.maximum(R,np.minimum(v,p-v))
        return R
def dir_of_gamma(p,a,b):
    # level lines a x + b y = c ; direction slope -a/b
    if b%p==0: return p
    return (-a*pow(b,-1,p))%p
def greedy_complete(P,mask,inf,cap,rng=None,allow_inf=True):
    """add affine points (and optionally points at infinity) greedily to block all lines with max load<=cap.
    returns (mask,inf) or None"""
    p=P.p; mask=mask.copy(); inf=set(inf)
    L=P.loads(mask,inf)
    if L.max()>cap or len(inf)>cap: return None
    empty=(L==0)
    score=np.zeros(p*p,dtype=np.int32)
    for d in range(p+1):
        if empty[d].any(): score+=empty[d][P.lid[d]]
    full=(L>=cap)
    forb=mask.copy()
    for d in range(p+1):
        if full[d].any(): forb|=full[d][P.lid[d]]
    while empty.any():
        # option: point at infinity for direction with most empties
        sc=np.where(forb,-1,score)
        if rng is not None: sc=sc+rng.random(p*p)*0.5
        x=int(np.argmax(sc)); best=sc[x]
        ne=empty.sum(1)
        dbest=int(np.argmax(ne))
        if allow_inf and len(inf)<cap and ne[dbest]>max(best,0)+0 and dbest not in inf and not full[dbest].any():
            # add point at infinity
            inf.add(dbest)
            for c in range(p):
                L[dbest,c]+=1
                if empty[dbest,c]:
                    empty[dbest,c]=False; score[P.linepts(dbest,c)]-=1
                if L[dbest,c]>=cap and not full[dbest,c]:
                    full[dbest,c]=True; forb[P.linepts(dbest,c)]=True
            continue
        if best<1: return None
        mask[x]=True; forb[x]=True
        for d in range(p+1):
            c=P.lid[d][x]; L[d,c]+=1
            if empty[d,c]:
                empty[d,c]=False; score[P.linepts(d,c)]-=1
            if L[d,c]>=cap and not full[d,c]:
                full[d,c]=True; forb[P.linepts(d,c)]=True
    return mask,inf
def cap_of(P,mask,inf):
    L=P.loads(mask,inf)
    return int(L.min()),int(max(L.max(),len(inf))),int(mask.sum())
