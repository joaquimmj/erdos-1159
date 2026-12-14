import json,sys
import os
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '../../../..'))
WDIR = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0,os.path.join(WDIR,'scripts'))
from gf import GF, pg_points
F=GF(9); q=9
import gf
P=gf.PG(9).P  # same indexing as json
S=set(json.load(open(os.path.join(WDIR,'data/sets_q9.json')))[10])
def dot(u,x):
    r=0
    for a,b in zip(u,x): r=F.add[r][F.mul[a][b]]
    return r
# lines = same set of normalized triples as points (duality)
L=[[i for i,x in enumerate(P) if dot(u,x)==0] for u in P]
assert all(len(l)==q+1 for l in L)
load=[len(S.intersection(l)) for l in L]
through=[[] for _ in P]
for j,l in enumerate(L):
    for i in l: through[i].append(j)
s=len(S); from collections import Counter; print('s',s,Counter(load))
viol=[]
for j,l in enumerate(L):
    w=load[j]; r=s-w-q
    if r<3 or r%3 or r//3>q-2: continue
    f=r//3
    n=sum(1 for R in l if R not in S and all(load[m] in (1,4) for m in through[R] if m!=j))
    if n>(q+2*f)/3: viol.append((w,f,n,(q+2*f)/3))
print('violations',viol)
clean=[R for R in range(len(P)) if R not in S and all(load[m] in (1,4) for m in through[R])]
print('clean',len(clean))
