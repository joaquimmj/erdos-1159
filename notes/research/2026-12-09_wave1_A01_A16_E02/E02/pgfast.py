import numpy as np
def incidence(p):
    N=p*p+p+1
    L=np.empty((N,p+1),dtype=np.int32)
    xs=np.arange(p,dtype=np.int64)
    inv=np.array([0]+[pow(i,p-2,p) for i in range(1,p)],dtype=np.int64)
    def idx_aff(x,y): return x*p+y
    def line_points(a,b,c):
        pts=[]
        if b%p:
            y=(-(a*xs+c)*inv[b%p])%p
            aff=idx_aff(xs,y)
            # infinity point on this line: (x,1,0) with a x + b =0
            if a%p: inf=p*p+((-b*inv[a%p])%p)
            else: inf=p*p+p  # (1,0,0): a*1=0
            return np.concatenate([aff,[inf]])
        elif a%p:  # b=0: a x + c z=0 -> x = -c/a (z=1), all y; plus (0,1,0) -> index p*p+0
            x=(-c*inv[a%p])%p
            aff=idx_aff(np.full(p,x),xs)
            return np.concatenate([aff,[p*p+0]])
        else: # line at infinity z=0
            return np.concatenate([p*p+xs,[p*p+p]])
    # line coords by same indexing: (a,b,1),(a,1,0),(1,0,0)
    for a in range(p):
        for b in range(p):
            L[a*p+b]=line_points(a,b,1)
    for a in range(p): L[p*p+a]=line_points(a,1,0)
    L[p*p+p]=line_points(1,0,0)
    return L
