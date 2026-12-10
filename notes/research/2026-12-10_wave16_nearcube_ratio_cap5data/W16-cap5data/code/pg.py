import numpy as np, itertools, functools
@functools.lru_cache(None)
def plane(p):
    pts=[]
    for a in range(p):
        for b in range(p): pts.append((a,b,1))
    for a in range(p): pts.append((a,1,0))
    pts.append((1,0,0))
    P=np.array(pts,dtype=np.int64)
    idx={t:i for i,t in enumerate(pts)}
    inc=((P@P.T)%p==0)  # line i (dual coords pts[i]) contains point j
    return pts,P,idx,inc
def norm(v,p):
    v=[x%p for x in v]
    for i in (2,1,0):
        if v[i]:
            inv=pow(v[i],-1,p); return tuple(x*inv%p for x in v)
    raise ValueError
def load(path,p):
    S=set()
    for line in open(path):
        line=line.split('#')[0].split()
        if len(line)!=3: continue
        try: v=[int(x) for x in line]
        except: continue
        S.add(norm(v,p))
    return S
def loads(S,p):
    pts,P,idx,inc=plane(p)
    v=np.zeros(len(pts),dtype=np.int64)
    for t in S: v[idx[norm(t,p)]]=1
    return inc.astype(np.int64)@v, v
