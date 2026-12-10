import itertools
def norm(v,p):
    v=[x%p for x in v]
    for x in v:
        if x:
            inv=pow(x,-1,p); return tuple(y*inv%p for y in v)
def pg2(p):
    pts=sorted({norm(v,p) for v in itertools.product(range(p),repeat=3) if any(v)})
    idx={P:i for i,P in enumerate(pts)}
    lines=[[idx[P] for P in pts if sum(a*b for a,b in zip(L,P))%p==0] for L in pts]
    return pts,idx,lines
