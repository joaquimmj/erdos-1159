"""Independent verifier (pure python, no shared code): reads a coords file 'x y z' per line (p in header '# p=..'),
enumerates all lines of PG(2,p) as normalized (a,b,c), counts points with a x + b y + c z = 0 mod p."""
import sys, collections
def normalize(v,p):
    v=[a%p for a in v]
    for i in range(3):
        if v[i]:
            inv=pow(v[i],p-2,p); return tuple((a*inv)%p for a in v)
def run(path):
    p=None; pts=set()
    for line in open(path):
        if line.startswith('#'):
            if 'p=' in line: p=int(line.split('p=')[1].split()[0])
            continue
        if line.strip(): pts.add(tuple(int(a) for a in line.split()))
    pts={normalize(v,p) for v in pts}
    lines={normalize((a,b,c),p) for a in range(p) for b in range(p) for c in range(p) if (a,b,c)!=(0,0,0)}
    assert len(lines)==p*p+p+1
    cnt=collections.Counter()
    for l in lines:
        cnt[sum(1 for P in pts if (l[0]*P[0]+l[1]*P[1]+l[2]*P[2])%p==0)]+=1
    print(path.split('/')[-1],'p=',p,'|S|=',len(pts),'min load',min(cnt),'max load',max(cnt),'spectrum',dict(sorted(cnt.items())))
for f in sys.argv[1:]: run(f)
