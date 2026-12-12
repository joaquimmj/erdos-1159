import sys,json
from core import *
from pcl import pstatus
from misc import ratios_all
from ptri import ptriangle
def minimal(S,Lines,ld):
    return all(any(x in L and ld[li]==1 for li,L in enumerate(Lines)) for x in S)
D='/home/user/erdos-1159/notes/research/2026-12-10_wave2_pclosed/W2-pclosed-test/'
res=Counter()
for p,fns in [(5,['t5.json','A11_cap4_p5.json']),(7,['g7any.json','m7_s12.json','m7_s13.json','m7_s14.json','g7c4.json','g7c5.json','g7c6.json']),(11,['m11any.json','m11c6.json','g11c5.json','A11_cap4_p11.json','g11c4_cyc.json'])]:
    P,Lines=build(p)
    for fn in fns:
        for S in json.load(open(D+fn))[:150]:
            ld=loads(S,Lines)
            if len(S)-p-1>=p or not minimal(S,Lines,ld): continue
            aff=affine(S,p,P,Lines);G,K=redei(aff,p); st=pstatus(G,K,p)
            r=ratios_all(aff,p)
            vals=tuple(sorted(set(str(k[1]) for k in r)))
            res[(p,len(S),max(ld),st,vals if st!='no' else ('2' in vals and len(vals)==1, len(vals)))]+=1
for p in [11,13,17,19]:
    P,Lines=build(p); idx={pt:i for i,pt in enumerate(P)}
    S=sorted(idx[x] for x in ptriangle(p)); aff=affine(S,p,P,Lines); G,K=redei(aff,p)
    res[(p,'ptri',pstatus(G,K,p) if p<17 else '?',tuple(sorted(set(str(k[1]) for k in ratios_all(aff,p)))))]+=1
for k,v in sorted(res.items(),key=str): print(k,v)
