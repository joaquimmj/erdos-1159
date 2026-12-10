import sys, numpy as np
def check(fn):
    L=[l.split() for l in open(fn) if l.strip() and not l.startswith('#')]
    hdr=open(fn).readline()
    import re
    p=int(re.search(r'PG\(2,(\d+)\)',hdr).group(1)) if 'PG(2' in hdr else int(sys.argv[2])
    P=np.array([[int(a) for a in x] for x in L],dtype=np.int64)%p
    # normalize & dedupe
    def norm(v):
        v=list(v)
        for i in range(3):
            if v[i]: inv=pow(int(v[i]),p-2,p); return tuple(int(x*inv%p) for x in v)
    S=set(norm(v) for v in P); assert None not in S
    P=np.array(sorted(S),dtype=np.int64)
    # all lines
    lines=[(1,a,b) for a in range(p) for b in range(p)]+[(0,1,b) for b in range(p)]+[(0,0,1)]
    Lm=np.array(lines,dtype=np.int64)
    cnt=np.zeros(len(lines),dtype=np.int64)
    for i in range(0,len(P),200):
        cnt+=((Lm@P[i:i+200].T)%p==0).sum(1)
    return p,len(S),cnt.min(),cnt.max()
for fn in sys.argv[1:]:
    print(fn.split('/')[-1],check(fn))
