import sys, itertools
from analyze import *
def maxcubic(R,p):
    V=[mono(P,p) for P in R]; best=0
    for S in itertools.combinations(range(len(R)),9):
        ns=nullspace([V[i][:] for i in S],p)
        if len(ns)==1: cands=[ns[0]]
        elif len(ns)==2: cands=[ns[0]]+[[(a+t*b)%p for a,b in zip(ns[1],ns[0])] for t in range(p)]
        else:
            cands=[]
            for coef in itertools.product(range(p),repeat=len(ns)):
                if any(coef): cands.append([sum(c*b[k] for c,b in zip(coef,ns))%p for k in range(10)])
        for c in cands:
            cnt=sum(1 for v in V if sum(a*b for a,b in zip(c,v))%p==0)
            best=max(best,cnt)
    return best
f=open(sys.argv[1]).read().split('\n'); p=int(f[0].split()[0].split('=')[1])
R=[tuple(map(int,l.split())) for l in f[1:] if l.strip()]
print(sys.argv[1],'exact max points on a cubic:',maxcubic(R,p),'of',len(R))
