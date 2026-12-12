"""PG(2,p) helpers with the SAME point/line indexing as sa3.c:
points 0..p^2-1: (x,y,1) idx x*p+y; p^2+x: (x,1,0); p^2+p: (1,0,0). Lines same coords; P on l iff dot==0."""
import numpy as np
def coords(p):
    co=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    return np.array(co,dtype=np.int64)
def incid(p):
    co=coords(p); M=(co@co.T)%p==0
    return co,M  # M[P,l]
def norm(v,p):
    v=[int(a)%p for a in v]
    for i in (2,1,0):
        if v[i]:
            inv=pow(v[i],p-2,p); return tuple((a*inv)%p for a in v)
    return None
def index_of(v,p):
    x,y,z=norm(v,p)
    if z==1: return x*p+y
    if y==1: return p*p+x
    return p*p+p
def loads(p,S,M=None):
    if M is None: _,M=incid(p)
    x=np.zeros(M.shape[0],bool); x[list(S)]=True
    return M[x].sum(0)
def verify(p,S,C):
    L=loads(p,S); return L.min()>=1 and L.max()<=C, L
def minimal_points(p,S,M=None):
    """points of S that are essential (lie on a tangent line)"""
    if M is None: _,M=incid(p)
    L=loads(p,S,M); return [P for P in S if ((L==1)&M[P]).any()]
