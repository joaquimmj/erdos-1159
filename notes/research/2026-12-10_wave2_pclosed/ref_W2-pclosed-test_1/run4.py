import json,random
from indep import *
from collections import Counter
D='scratch/atk/W2-pclosed-test/'
p=11; S=json.load(open(D+'A11_cap4_p11.json'))[0]
pts,lines=pg(p); Ss=set(S)
ld=[len([i for i in L if i in Ss]) for L in lines]
print('line spectrum',Counter(ld))
rng=random.Random(5)
tg=tangents(S,lines); Qi,tl=tg[0]
A,B=foliation(p,S,pts,lines,Qi,tl,rng)
deg=lambda P:max(i+j for i,j in P)
print('deg A,B',deg(A),deg(B))
ev=lambda P,x,y: sum(c*pow(x,i,p)*pow(y,j,p) for (i,j),c in P.items())%p
z=[(x,y) for x in range(p) for y in range(p) if ev(A,x,y)==0 and ev(B,x,y)==0]
print('affine rational zeros',len(z))
