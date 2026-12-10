# Basic PG(2,p) tools (prime p) and loaders. Independent of repo code.
import itertools, json, os, re
REPO='/home/user/erdos-1159'
def norm(v,p):
    v=[x%p for x in v]
    for i in (2,1,0):
        if v[i]:
            iv=pow(v[i],p-2,p); return tuple(x*iv%p for x in v)
    raise ValueError('zero')
def allpoints(p):
    P=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    return P
def cross(a,b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def det3(a,b,c): return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def profile(S,p):
    """returns dict k->number of lines meeting S in k points, over PG(2,p)"""
    S=[norm(v,p) for v in S]; Sset=set(S); assert len(Sset)==len(S)
    from collections import Counter
    c=Counter()
    for L in allpoints(p):  # dual coords
        k=sum(1 for v in S if (v[0]*L[0]+v[1]*L[1]+v[2]*L[2])%p==0)
        c[k]+=1
    return dict(c)
def mlines(S,p):
    """lines of M(S): maximal collinear subsets with >=2 points (as sorted tuples of indices)"""
    n=len(S); seen={}
    for i,j in itertools.combinations(range(n),2):
        L=norm(cross(S[i],S[j]),p)
        seen.setdefault(L,set()).update((i,j))
    return [tuple(sorted(s)) for s in seen.values()]
def load_coords(path):
    pts=[]
    for line in open(path):
        line=line.split('#')[0].strip()
        if not line: continue
        t=[int(x) for x in re.split(r'[ ,]+',line) if x]
        if len(t)==3: pts.append(tuple(t))
    return pts
