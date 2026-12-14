import sys,numpy as np
def norm(v,p):
    v=[x%p for x in v]
    for x in v:
        if x: i=pow(x,p-2,p); return tuple(y*i%p for y in v)
p=int(sys.argv[1])
for f in sys.argv[2:]:
    pts=[]
    for l in open(f):
        t=l.split()
        if l.startswith('#') or len(t)<2: continue
        try: v=list(map(int,t[:3]))
        except: continue
        if len(v)==2: v=v+[1]
        pts.append(norm(v,p))
    P=np.array(sorted(set(pts)))
    L=np.array([(a,b,1) for a in range(p) for b in range(p)]+[(a,1,0) for a in range(p)]+[(1,0,0)])
    ld=((L@P.T)%p==0).sum(1)
    print(f.split('/')[-1],len(pts),len(P),ld.min(),ld.max())
