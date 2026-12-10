import sys
def norm(v,p):
    for x in v:
        if x%p:
            inv=pow(x,p-2,p); return tuple(y*inv%p for y in v)
for f in sys.argv[1:]:
    p=int(f.split('/')[-1].split('_')[0][1:])
    S=set()
    for l in open(f):
        if l.startswith('#') or not l.strip(): continue
        S.add(norm(tuple(int(t) for t in l.split()),p))
    pts=[(1,a,b) for a in range(p) for b in range(p)]+[(0,1,b) for b in range(p)]+[(0,0,1)]
    hist={}
    for L in pts:
        c=sum(1 for P in S if (L[0]*P[0]+L[1]*P[1]+L[2]*P[2])%p==0)
        hist[c]=hist.get(c,0)+1
    print(f,p,len(S),sorted(hist.items()))
