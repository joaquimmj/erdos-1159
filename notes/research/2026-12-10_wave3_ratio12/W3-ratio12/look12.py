import json
from core import *
from pcl import *
from c2scan import analyze
p=7;P,Lines=build(p)
D='/home/user/erdos-1159/notes/research/2026-12-10_wave2_pclosed/W2-pclosed-test/'
sets=[S for S in json.load(open(D+'m7_s12.json')) if max(loads(S,Lines))==4]
print(len(sets))
S=sets[0]; ld=loads(S,Lines); print(Counter(ld))
print([P[i] for i in S])
aff=affine(S,p,P,Lines); G,K=redei(aff,p); print('G',G);print('K',K)
print(analyze(S,p,P,Lines))
# divergence
v1={k:(-c)%p for k,c in K.items()}
div=add(dT(v1,p),dm(G,p),p); print('div',div)
