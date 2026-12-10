import itertools,collections
def norm(v,p):
    v=[x%p for x in v]
    for i in range(3):
        if v[i]:
            inv=pow(v[i],p-2,p); return tuple(x*inv%p for x in v)
def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def lines_of(S,p):
    L=collections.defaultdict(set)
    for a,b in itertools.combinations(range(len(S)),2):
        L[norm(cross(S[a],S[b]),p)].update([a,b])
    return [tuple(sorted(v)) for v in L.values() if len(v)>=3]
