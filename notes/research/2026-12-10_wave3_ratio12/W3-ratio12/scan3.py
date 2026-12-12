import sys,json
from core import *
from pcl import pstatus
from c2scan import analyze
def minimal(S,Lines,ld):
    return all(any(x in L and ld[li]==1 for li,L in enumerate(Lines)) for x in S)
p=int(sys.argv[1]); P,Lines=build(p)
res=Counter()
for fn in sys.argv[3:]:
  for S in json.load(open(fn))[:int(sys.argv[2])]:
    ld=loads(S,Lines)
    if not minimal(S,Lines,ld) or len(S)-p-1>=p: continue
    aff=affine(S,p,P,Lines); G,K=redei(aff,p)
    st=pstatus(G,K,p)
    a=analyze(S,p,P,Lines)
    r2=tuple(sorted(set(str(k[2]) for k in a if k[1]=="ratio")))
    res[(len(S),max(ld),st,r2)]+=1
for k,v in sorted(res.items(),key=str): print(k,v)
