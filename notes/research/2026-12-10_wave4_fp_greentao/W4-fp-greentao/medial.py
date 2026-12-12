import sys,random
from analyze import *
from collections import defaultdict
def load(fn):
    f=open(fn).read().split('\n'); p=int(f[0].split()[0].split('=')[1])
    return p,[tuple(map(int,l.split())) for l in f[1:] if l.strip()]
def medial_fraction(p,R,samples=200000,seed=0):
    n=len(R); L=defaultdict(list)
    for i in range(n):
        for j in range(i+1,n): L[norm(cross(R[i],R[j],p),p)].append((i,j))
    op={}
    for l,prs in L.items():
        pts=set(x for pr in prs for x in pr)
        if len(pts)==3:
            a,b,c=sorted(pts); op[(a,b)]=c;op[(b,a)]=c;op[(a,c)]=b;op[(c,a)]=b;op[(b,c)]=a;op[(c,b)]=a
    rnd=random.Random(seed); tot=med=0
    for _ in range(samples):
        x,y,z,w=rnd.sample(range(n),4)
        a=op.get((x,y));b=op.get((z,w));c=op.get((x,z));d=op.get((y,w))
        if None in (a,b,c,d) or len({x,y,z,w,a,b,c,d})<8: continue
        e=op.get((a,b)); e2=op.get((c,d))
        if e is None or e2 is None: continue
        tot+=1; med+=(e==e2)
    return med,tot
for fn in sys.argv[1:]:
    p,R=load(fn); m,t=medial_fraction(p,R)
    print(fn, 'm',len(R),'rank',rank(R,p),'medial %d/%d = %.3f'%(m,t,m/max(t,1)))
