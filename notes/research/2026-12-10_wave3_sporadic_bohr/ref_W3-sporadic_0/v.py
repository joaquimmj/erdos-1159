import sys
from collections import Counter
def norm(v,p):
    v=[x%p for x in v]
    for i in range(3):
        if v[i]:
            inv=pow(v[i],p-2,p); return tuple(x*inv%p for x in v)
def pts(p):
    s=set()
    for a in range(p):
        for b in range(p):
            s.add(norm((a,b,1),p))
        s.add(norm((a,1,0),p))
    s.add((1,0,0)); return list(s)
for f in sys.argv[1:]:
    L=[l.split() for l in open(f) if l.strip() and not l.startswith('#')]
    head=open(f).readline().strip()
    import re
    p=int(re.search(r'p=(\d+)',head).group(1)) if 'p=' in head else int(re.search(r'_[pq](\d+)',f).group(1))
    S=set(norm(tuple(map(int,x)),p) for x in L)
    P=pts(p); assert len(P)==p*p+p+1
    spec=Counter()
    for l in P:
        spec[sum(1 for s in S if (s[0]*l[0]+s[1]*l[1]+s[2]*l[2])%p==0)]+=1
    E=sum((k-1)*v for k,v in spec.items() if k>=1)
    print(f.split('/')[-1],head,'p',p,'|S|',len(S),len(L),'min',min(spec),'max',max(spec),dict(sorted(spec.items())),'E',E)
