import sys; sys.path.insert(0,'.')
from fol import *
def read(fn):
    S=[]
    for line in open(fn):
        if line.startswith('#') or not line.strip(): continue
        S.append(tuple(int(t) for t in line.split()[:3]))
    return S
import collections
for fn,p in [('/home/user/erdos-1159/results/q11_cap4.txt',11),('/home/user/erdos-1159/results/q13_cap5_illes_pisinger24.txt',13),('/home/user/erdos-1159/results/q7_cap4.txt',7),('/home/user/erdos-1159/results/q13_cap5.txt',13)]:
    S=[norm(s,p) for s in read(fn)]
    L=loads(S,p)
    print(fn.split('/')[-1],p,'n',len(S),'min load',min(L.values()),'cap',max(L.values()))
    S2=minimalize(S,p); print(' minimal n',len(S2))
    S=S2; n=len(S); L=loads(S,p)
    print(' line types',sorted(collections.Counter(L.values()).items()))
    tau=[sum(1 for l in L if L[l]==1 and (s[0]*l[0]+s[1]*l[1]+s[2]*l[2])%p==0) for s in S]
    print(' tangents per point',sorted(tau))
    d=n-p-1
    if d<p:
        B,ms=log_derivations(S,p,d)
        print(' d',d,'nullspace dim',len(B),'euler dim',(d+1)*d//2)
