import numpy as np, itertools, sys
def points(p):
    P=[(1,y,z) for y in range(p) for z in range(p)]+[(0,1,z) for z in range(p)]+[(0,0,1)]
    return np.array(P,dtype=np.int64)
def norm(v,p):
    v=[int(a)%p for a in v]
    for a in v:
        if a: inv=pow(a,p-2,p); return tuple(x*inv%p for x in v)
    raise ValueError
def loads(S,p):
    L=points(p)  # lines = same coords (self-dual)
    M=(L@S.T)%p==0
    return M.sum(1), L, M
def read(fn):
    S=[]
    for ln in open(fn):
        ln=ln.split('#')[0].split()
        if len(ln)==3: S.append(tuple(map(int,ln)))
    return S
