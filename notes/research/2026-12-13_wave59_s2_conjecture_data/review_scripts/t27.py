import sys, random; sys.path.insert(0,'.')
from ff import *
G=PG(3,3); q=G.q
neg=[next(b for b in range(q) if G.add[a][b]==0) for a in range(q)]
cube=lambda x:G.mul[x][G.mul[x][x]]
def nrm(v):
    f=next(x for x in v if x); iv=G.inv[f]; return G.idx[tuple(G.mul[iv][x] for x in v)]
A=set()
for x in range(q):
    c=cube(x); A.add(nrm((x,c,1))); A.add(nrm((x,neg[c],1)))
ideal=[i for i,P in enumerate(G.pts) if P[2]==0]
best=None
for j in ideal:
    T=A|{j}; S=set(T)
    load=[sum(1 for i in G.on[L] if i in S) for L in range(G.n)]
    if min(load)>=1 and (best is None or max(load)<best[0]): best=(max(load),sorted(T))
print('two-graph size',len(best[1]),'maxload',best[0])
print('twograph',census(G,best[1]),flush=True)
rng=random.Random(3)
for k in range(2):
    R=rng.sample(range(G.n),80); print('rand80',census(G,R),flush=True)
