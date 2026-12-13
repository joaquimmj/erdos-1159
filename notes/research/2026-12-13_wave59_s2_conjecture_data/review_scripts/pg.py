import itertools, numpy as np
def plane(p):
    pts=[]
    for a in range(p):
        for b in range(p): pts.append((a,b,1))
    for a in range(p): pts.append((a,1,0))
    pts.append((1,0,0))
    P=np.array(pts); M=(P@P.T)%p==0   # lines indexed by same triples (self-dual)
    return P, M.astype(np.int64)  # M[l,pt]
