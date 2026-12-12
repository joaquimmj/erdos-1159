import itertools
def norm(v,p):
    for x in v:
        if x%p:
            inv=pow(x,p-2,p); return tuple((y*inv)%p for y in v)
def points(p):
    P=set()
    for v in itertools.product(range(p),repeat=3):
        if any(v): P.add(norm(v,p))
    return sorted(P)
def lines(p):
    pts=points(p)
    return {L:frozenset(x for x in pts if sum(a*b for a,b in zip(L,x))%p==0) for L in pts}
def load(fn):
    pts=[]
    for l in open(fn):
        l=l.strip()
        if not l or l[0]=='#': continue
        pts.append(tuple(map(int,l.split())))
    return pts
