import sys
from analyze import *
f=open(sys.argv[1]).read().split('\n'); p=int(f[0].split()[0].split('=')[1])
R=[tuple(map(int,l.split())) for l in f[1:] if l.strip()]
from collections import defaultdict
L=defaultdict(set)
for i in range(len(R)):
  for j in range(i+1,len(R)):
    l=norm(cross(R[i],R[j],p),p); L[l]|={i,j}
two=[tuple(sorted(s)) for s in L.values() if len(s)==2]
deg2=Counter(x for s in two for x in s)
print('2-line degree per point',sorted(deg2.values()), 'points with deg2', len(deg2))
