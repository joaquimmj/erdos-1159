import sys
sys.path.insert(0,'.')
from gen124 import plane
p=int(sys.argv[1]); f=sys.argv[2]
pts,idx,lines,inc=plane(p); N=len(pts)
lits=set()
for line in open(f):
    if line.startswith('v'):
        lits.update(int(t) for t in line.split()[1:])
S=[i for i in range(N) if (i+1) in lits]
from collections import Counter
c=Counter(sum(1 for i in L if i in set(S)) for L in inc)
print('size',len(S),'line types',sorted(c.items()))
print('S=',[pts[i] for i in S])
