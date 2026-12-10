import numpy as np
def build(p):
    # points: normalized (x,y,1),(x,1,0),(1,0,0); index
    pts=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    P=np.array(pts,dtype=np.int64); N=len(P)
    lines=P.copy()  # same normalization for line coords
    # incidence: for each line, points with dot=0
    D=(lines@P.T)%p   # N x N might be big: p=101 -> 10303^2=1e8 ok-ish; use chunks
    return P
def index_of(V,p):
    V=V%p
    x,y,z=V[:,0],V[:,1],V[:,2]
    inv=np.array([0]+[pow(i,p-2,p) for i in range(1,p)],dtype=np.int64)
    out=np.empty(len(V),dtype=np.int64)
    m=z!=0; iz=inv[z[m]]; out[m]=((x[m]*iz)%p)*p+(y[m]*iz)%p
    m2=(z==0)&(y!=0); iy=inv[y[m2]]; out[m2]=p*p+(x[m2]*iy)%p
    m3=(z==0)&(y==0); out[m3]=p*p+p
    return out
def incid(p):
    pts=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    P=np.array(pts,dtype=np.int64); N=len(P)
    L=np.empty((N,p+1),dtype=np.int64)
    for i in range(N):
        a,b,c=P[i]
        L[i]=np.nonzero((P@np.array([a,b,c]))%p==0)[0]
    return P,L
