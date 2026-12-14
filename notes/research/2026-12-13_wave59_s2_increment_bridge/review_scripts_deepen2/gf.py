import numpy as np, itertools
def make_field(p, r):
    q = p**r
    if r == 1:
        add = (np.arange(q)[:,None]+np.arange(q)[None,:])%p
        mul = (np.arange(q)[:,None]*np.arange(q)[None,:])%p
        return q, add, mul
    # elements as base-p digit vectors; find primitive monic poly of degree r
    def tovec(a): return [(a//p**i)%p for i in range(r)]
    def toint(v): return sum(int(c)*p**i for i,c in enumerate(v))
    for coeffs in itertools.product(range(p), repeat=r):
        if coeffs[0]==0: continue
        # x^r = -sum coeffs[i] x^i
        def mulx(v):
            top=v[-1]; w=[0]+v[:-1]
            return [(w[i]-top*coeffs[i])%p for i in range(r)]
        v=[1]+[0]*(r-1); powers=[]
        seen=set()
        for k in range(q-1):
            a=toint(v)
            if a in seen: break
            seen.add(a); powers.append(a); v=mulx(v)
        if len(powers)==q-1 and toint(v)==1:
            break
    exp=np.array(powers+powers); log=np.zeros(q,dtype=np.int64)
    for k,a in enumerate(powers): log[a]=k
    vec=np.array([tovec(a) for a in range(q)])
    add=np.zeros((q,q),dtype=np.int64)
    for a in range(q):
        add[a]=((vec[a][None,:]+vec)%p) @ (p**np.arange(r))
    mul=np.zeros((q,q),dtype=np.int64)
    for a in range(1,q):
        mul[a,1:]=exp[log[a]+log[1:]]
    return q, add, mul
def plane(q):
    pts=[]
    for a in range(q):
        for b in range(q): pts.append((a,b,1))
    for a in range(q): pts.append((a,1,0))
    pts.append((1,0,0))
    return np.array(pts)
def loads(Spts, lines, add, mul):
    L=np.zeros(len(lines),dtype=np.int64)
    for P in Spts:
        d=add[add[mul[lines[:,0],P[0]], mul[lines[:,1],P[1]]], mul[lines[:,2],P[2]]]
        L+= (d==0)
    return L
