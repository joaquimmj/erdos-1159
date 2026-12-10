import json,sys
from plane import *; from check import check
def readset(fn,q,pts):
    idx={P:i for i,P in enumerate(pts)}
    S=[]
    for line in open(fn):
        line=line.strip()
        if not line or line[0]=='#': continue
        v=tuple(int(x) for x in line.split()[:3])
        S.append(idx[v])
    return S
for q,fn in [(7,'/home/user/erdos-1159/results/q7_cap4.txt'),(11,'/home/user/erdos-1159/results/q11_cap4.txt')]:
    pts,lines=pg(q); S=readset(fn,q,pts); print(q,fn,check(q,lines,S))
pts,lines=pg(11)
d=json.load(open('/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/data/best_sets/best_p11.json'))
print(d.keys())
