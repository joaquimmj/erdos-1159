# Independent verifier: reads homogeneous coordinates (x y z) over F_p, checks every line of PG(2,p).
import sys, numpy as np
def lines(p):
    L=[(0,0,1)]+[(0,1,c) for c in range(p)]+[(1,b,c) for b in range(p) for c in range(p)]
    return np.array(L,dtype=np.int64)
def norm(v,p):
    v=[x%p for x in v]
    for i in range(3):
        if v[i]:
            inv=pow(v[i],p-2,p); return tuple(x*inv%p for x in v)
    raise ValueError('zero vector')
for f in sys.argv[2:]:
    p=int(sys.argv[1]) if sys.argv[1]!='auto' else None
    pts=[]
    for line in open(f):
        line=line.strip()
        if not line or line[0]=='#': 
            if p is None and 'PG(2,' in line: p=int(line.split('PG(2,')[1].split(')')[0])
            continue
        pts.append(tuple(int(t) for t in line.replace(',',' ').split()[:3]))
    P=np.array(sorted(set(norm(v,p) for v in pts)),dtype=np.int64)
    assert len(P)==len(pts), ('duplicate points',len(P),len(pts))
    Lm=lines(p); M=(Lm@P.T)%p==0; c=M.sum(1)
    h=np.bincount(c)
    print(f, 'p=',p,'|S|=',len(P),'min',c.min(),'max',c.max(),'hist',{i:int(h[i]) for i in range(len(h)) if h[i]}, 'nlines',len(Lm))
