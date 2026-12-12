import sys
from collections import Counter
p=int(sys.argv[1]); lits=set()
for l in open(sys.argv[2]):
    if l.startswith('v'): lits.update(int(t) for t in l.split()[1:])
S=[(0,0,1)]+[(1,mu,z) for mu in range(p) for z in range(p) if (p*mu+z+1) in lits]
def on(L,P): return sum(a*b for a,b in zip(L,P))%p==0
lines=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
print(len(S), sorted(Counter(sum(on(L,P) for P in S) for L in lines).items()))
