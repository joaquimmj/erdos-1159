import sys
from collections import Counter
for fn in sys.argv[1:]:
    f=open(fn).read().split('\n'); p=int(f[0].split()[0].split('=')[1])
    R=[tuple(map(int,l.split())) for l in f[1:] if l.strip()]
    L=[(a,b,1) for a in range(p) for b in range(p)]+[(a,1,0) for a in range(p)]+[(1,0,0)]
    ld=Counter(sum(1 for P in R if sum(x*y for x,y in zip(P,l))%p==0) for l in L)
    D=sum(c*k*(k-1)//2 for k,c in ld.items() if k not in (0,1,3))
    print(fn.split('/')[-1],len(R),{k:v for k,v in sorted(ld.items()) if k>=2},'D',D,'D/m %.2f'%(D/len(R)))
