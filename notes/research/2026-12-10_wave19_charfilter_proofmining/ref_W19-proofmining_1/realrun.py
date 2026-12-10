import pickle,json,sys
sys.path.insert(0,'/home/user/erdos-1159/src')
from collections import Counter
from geom import pg,incidence
from realise import find
import canon
from gen_cube import plane
from localext import construct, ok
ctrl=json.load(open('controls.json'))
planes={q:pg(q) for q in (8,9,16,17,19,23) }
# q13 multi-line frame-free types
p=13; pts,idx,lines=plane(p); n=len(pts)
pl13=[[] for _ in range(n)]
for j,L in enumerate(lines):
    for i in L: pl13[i].append(j)
canon.setup(lines)
A,B,C=pickle.load(open('q13split.pkl','rb'))
ba=Counter(canon.canon(list(c),lines,pl13,{},{},None,frame=False) for c in C)
tot=len(C); top=ba.most_common(10)
print('q13 multi-line: top-10 frame-free types cover',sum(v for _,v in top),'/',tot)
for key,v in top:
    row=[str(v),''.join(x[0] for x in key[0])]
    for q,(F,pts_,lines_,idx_) in planes.items():
        pl_=incidence(lines_,len(pts_)); 
        r=find(key,lines_,pl_,None,tries=200000)
        tag='R' if r else '-'
        if r:
            Aa=[x for x,c in zip(r,key[0]) if c[0]=='i']; Bb=[x for x,c in zip(r,key[0]) if c[0]=='o']
            S=construct(q,lines_,pl_,Aa,Bb); tag+= 'L' if (S is not None and ok(lines_,set(r),S,Aa,Bb)) else 'x'
        if str(q) in ctrl:
            rc=find(key,lines_,pl_,ctrl[str(q)],tries=500000); tag+='C' if rc else 'c'
        row.append(f'q{q}:{tag}')
    print(' '.join(row), [sorted(b) for b in __import__('realise').type_lines(key)[1] if len(b)>=3])
