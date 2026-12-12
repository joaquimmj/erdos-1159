import sys
sys.path.insert(0,'/home/user/erdos-1159/src')
from gen_cube import plane, norm
def load(fn,p):
    T=[]
    for ln in open(fn):
        ln=ln.split('#')[0].split()
        if len(ln)>=3: T.append(norm(tuple(int(v) for v in ln[:3]),p))
    return T
p=int(sys.argv[1]); fn=sys.argv[2]
pts,idx,lines=plane(p)
T=set(idx[P] for P in load(fn,p))
cnt=[sum(1 for i in L if i in T) for L in lines]
from collections import Counter
print(fn,'|T|',len(T),'spectrum',sorted(Counter(cnt).items()))
onL=[[] for _ in pts]
for j,L in enumerate(lines):
    for i in L: onL[i].append(j)
bad=[j for j in range(len(lines)) if cnt[j]>4 or cnt[j]<1]
best=None
for x in range(len(pts)):
    if x in T: continue
    s=[cnt[j]-(1 if x in lines[j] else 0) for j in range(len(lines))]
    v=sum(1 for u in s if u<1 or u>4)
    if best is None or v<best[0]: best=(v,pts[x])
print('one hole: min #violated lines',best)
# two holes
best2=None
nonT=[x for x in range(len(pts)) if x not in T]
for ii,x in enumerate(nonT):
  for y in nonT[ii+1:]:
    v=0
    for j in range(len(lines)):
        u=cnt[j]-(x in lines[j])-(y in lines[j])
        if u<1 or u>4: v+=1
    if best2 is None or v<best2[0]: best2=(v,pts[x],pts[y])
print('two holes: min #violated',best2)
