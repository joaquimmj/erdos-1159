import json,sys
from myplane import *
q,add,mul=gf(2,[1,1]); pts,idx,lines,dot=pg(q,add,mul)
inv={a:b for a in range(1,q) for b in range(1,q) if mul[a][b]==1}
def norm(p):
    for c in reversed(p):
        pass
    # normalize: last nonzero coordinate =1 per our listing (z=1, else y=1, else x=1)
    if p[2]: i=2
    elif p[1]: i=1
    else: i=0
    c=inv[p[i]]; return tuple(mul[c][x] for x in p)
d=json.loads(open(sys.argv[1]).readline())
S={idx[norm(tuple(p))] for p in d['points']}
ld=[len(S&set(L)) for L in lines]
print('s',len(S),'loads',sorted(set(ld)))
C=[idx[(0,0,1)],idx[(0,1,0)],idx[(1,0,0)]]
print('centres in S',[c in S for c in C])
bad=0
from collections import Counter
cnt=Counter()
for L,x in zip(lines,ld):
    k=sum(c in L for c in C); cnt[(k,x)]+=1
print(sorted(cnt.items()))
