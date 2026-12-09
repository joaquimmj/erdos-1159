import json
from pgp import *
from analyze2 import analyze
from gf import GF
p=11; P,idx,Lines=build(p)
S=[]
for line in open('/home/user/erdos-1159/results/q11_cap4.txt'):
    if line.startswith('#') or not line.strip(): continue
    v=[int(x) for x in line.split()]
    # normalize to my convention
    if v[2]%p: iz=pow(v[2],p-2,p); v=[v[0]*iz%p,v[1]*iz%p,1]
    elif v[1]%p: iy=pow(v[1],p-2,p); v=[v[0]*iy%p,1,0]
    else: v=[1,0,0]
    S.append(idx[tuple(v)])
json.dump([S],open('klein11.json','w'))
F=GF(p,3)
for o in analyze(S,p,P,Lines,F): print(o)
