import sys,json
from core import *
from pcl import pstatus
from bb import bbcheck
def minimal(S,Lines,ld):
    return all(any(x in L and ld[li]==1 for li,L in enumerate(Lines)) for x in S)
p=int(sys.argv[1]);P,Lines=build(p); res=Counter()
for fn in sys.argv[3:]:
    for S in json.load(open(fn))[:int(sys.argv[2])]:
        ld=loads(S,Lines)
        if len(S)-p-1>=p or not minimal(S,Lines,ld): continue
        aff=affine(S,p,P,Lines);G,K=redei(aff,p); st=pstatus(G,K,p)
        for seed in range(6):
            r=bbcheck(G,K,p,seed)
            N,J=map(int,r[0].split('/'))
            if N==r[3]: break
        else:
            res[(st,'chartfail')]+=1; continue
        res[(len(S),max(ld),st,'nondeg' if J==0 else 'deg', 'BBok' if (J>0 or int(r[1])%p==r[4]) else 'BBfail')]+=1
for k,v in sorted(res.items(),key=str): print(k,v)
