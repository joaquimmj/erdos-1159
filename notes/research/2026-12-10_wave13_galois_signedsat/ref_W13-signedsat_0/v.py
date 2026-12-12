import itertools
q=5
def norm(v):
    v=[x%q for x in v]
    for x in v:
        if x: inv=pow(x,q-2,q); return tuple(y*inv%q for y in v)
pts=sorted({norm(v) for v in itertools.product(range(q),repeat=3) if any(v)})
T=[(0,1,0),(0,1,4),(1,0,0),(1,0,1),(1,0,2),(1,0,3),(1,0,4),(1,1,0),(1,1,4),(1,2,0),(1,2,2),(1,3,1),(1,3,3),(1,4,3),(1,4,4)]
assert all(norm(t)==t for t in T)
m={p:0 for p in pts}
for t in T: m[t]=1
m[(0,0,1)]-=1
sums=[]
for l in pts:
    s=sum(m[p] for p in pts if sum(a*b for a,b in zip(l,p))%q==0); sums.append(s)
print(sorted(sums), min(sums),max(sums), len(set(T)))
from collections import Counter;print(Counter(sums))
# terminality: each T point on sum-1 line, x on sum-4 line
lines=[[p for p in pts if sum(a*b for a,b in zip(l,p))%q==0] for l in pts]
print(all(any(t in L and s==1 for L,s in zip(lines,sums)) for t in T), any((0,0,1) in L and s==4 for L,s in zip(lines,sums)))
