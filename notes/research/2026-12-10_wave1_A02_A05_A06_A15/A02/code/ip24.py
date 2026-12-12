import sys,random,itertools
sys.path.insert(0,'.')
from curvestruct import *
p,pts=load('/home/user/erdos-1159/results/q13_cap5_illes_pisinger24.txt')
ms=monos(3); E=[evalrow(q,ms,p) for q in pts]
found={}
for sub in itertools.combinations(range(len(pts)),9):
    if random.random()>0.02: continue
    ker=kernel([E[i] for i in sub],p)
    if len(ker)!=1: continue
    v=ker[0]; on=tuple(i for i in range(len(pts)) if sum(a*b for a,b in zip(E[i],v))%p==0)
    if len(on)>=16: found[on]=v
for on,v in sorted(found.items(),key=lambda t:-len(t[0]))[:5]:
    print(len(on),on,dict(zip(ms,v)))
