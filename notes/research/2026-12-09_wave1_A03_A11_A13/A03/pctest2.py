import random,sys,json
from pgp import *
from pcurv import run
p=int(sys.argv[1]); P,idx,Lines=build(p); N=len(P)
ptl=[[li for li,L in enumerate(Lines) if i in L] for i in range(N)]
res=[]
for trial in range(int(sys.argv[2])):
    S=set(random.sample(range(N),N//2))
    cnt=[sum(1 for i in L if i in S) for L in Lines]
    if min(cnt)==0: continue
    order=list(S); random.shuffle(order)
    for i in order:
        if all(cnt[l]>=2 for l in ptl[i]):
            S.remove(i)
            for l in ptl[i]: cnt[l]-=1
    S=sorted(S)
    if len(S)<=2*p:
        print(run(S,p,P,Lines), "maxload",max(cnt),flush=True)
