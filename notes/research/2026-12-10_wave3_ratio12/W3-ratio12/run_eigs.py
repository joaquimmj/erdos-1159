import sys,json
from core import *
from eigs import eigdata
from ptri import ptriangle
for p in [7,11,13]:
    P,Lines=build(p); idx={pt:i for i,pt in enumerate(P)}
    S=sorted(idx[x] for x in ptriangle(p))
    print('ptri',p,dict(eigdata(S,p,P,Lines)[0]))
D='/home/user/erdos-1159/notes/research/2026-12-10_wave2_pclosed/W2-pclosed-test/'
p=7;P,Lines=build(p)
for S in json.load(open(D+'A11_c4_p7_s13.json')): print('c4s13',dict(eigdata(S,p,P,Lines)[0]))
S=[S for S in json.load(open(D+'m7_s12.json')) if max(loads(S,Lines))==4][0]
print('hesse',dict(eigdata(S,p,P,Lines)[0]))
p=5;P,Lines=build(p)
S=json.load(open(D+'A11_cap4_p5.json'))[0]; print('p5s9',dict(eigdata(S,p,P,Lines)[0]))
p=11;P,Lines=build(p)
S=json.load(open(D+'A11_cap4_p11.json'))[0]; print('klein',dict(eigdata(S,p,P,Lines)[0]))
