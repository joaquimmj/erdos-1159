import numpy as np
def build(p):
    """PG(2,p), p prime. Index: (x,y,1)->x*p+y ; (x,1,0)->p*p+x ; (1,0,0)->p*p+p. Lines use same indexing (dual)."""
    N=p*p+p+1
    coords=np.zeros((N,3),dtype=np.int64)
    for x in range(p):
        for y in range(p):
            coords[x*p+y]=(x,y,1)
    for x in range(p): coords[p*p+x]=(x,1,0)
    coords[p*p+p]=(1,0,0)
    return N,coords
def index_of(v,p):
    x,y,z=[int(t)%p for t in v]
    if z: inv=pow(z,p-2,p); return ((x*inv)%p)*p+(y*inv)%p
    if y: inv=pow(y,p-2,p); return p*p+(x*inv)%p
    return p*p+p
def incidence(p):
    """returns array L[l] = sorted point indices on line l (shape N x (p+1))"""
    N,C=build(p)
    # point P on line l iff dot(P,l)=0 mod p
    L=np.zeros((N,p+1),dtype=np.int32)
    for l in range(N):
        d=(C@C[l])%p
        L[l]=np.nonzero(d==0)[0]
    return L
