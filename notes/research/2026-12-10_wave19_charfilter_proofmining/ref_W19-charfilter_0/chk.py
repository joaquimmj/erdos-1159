import sys,json
sys.path.insert(0,'scratch/atk/W19-charfilter')
from gf import GF,pg_points
F=GF(27);P=pg_points(F);q=27
# field sanity: distributivity spot check
import random
for _ in range(2000):
    a,b,c=[random.randrange(27) for _ in range(3)]
    assert F.mul[a][F.add[b][c]]==F.add[F.mul[a][b]][F.mul[a][c]]
    assert F.mul[a][F.mul[b][c]]==F.mul[F.mul[a][b]][c]
S=json.load(open('scratch/atk/W19-charfilter/sets_q27.json'))[0]
def dot(a,b):
    s=0
    for x,y in zip(a,b): s=F.add[s][F.mul[x][y]]
    return s
cnt=[sum(1 for i in S if dot(L,P[i])==0) for L in P]
print(len(S),len(set(S)),min(cnt),max(cnt))
