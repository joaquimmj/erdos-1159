import sys; sys.path.insert(0,'.')
import numpy as np
from gf import make
from collections import Counter
r=int(sys.argv[1]); mp={3:[2,2,0,1],5:[1,2,0,0,0,1]}[r]   # x^5+2x+1 over F3
F=make(r,mp); q=F['q']
MUL=np.array(F['mul'],dtype=np.int32); ADD=np.array(F['add'],dtype=np.int32); NEG=np.array(F['neg'])
pw=np.array(F['pw']); lg=F['lg']
# check irreducible: primitive element found of order q-1 implies field
assert len(set(F['pw']))==q-1
A=np.arange(q)
def genhist(c,s,t):
    # torus points with y^s = c x^t  and -c ; affine generic lines y = a x + b, a,b != 0
    L=np.zeros((q,q),dtype=np.int32)
    lc=lg[c]
    for sign in (c, int(NEG[c])):
        ls=lg[sign]
        for k in range(q-1):
            x=pw[k]
            # y^s = sign x^t : y = pw[m] with s m = ls + t k mod q-1
            for m in range(q-1):
                if (s*m - ls - t*k)%(q-1)==0:
                    y=pw[m]
                    b=ADD[y, NEG[MUL[A,x]]]
                    L[A,b]+=1
    # vertex (0,0,1) is on lines with b=0 -> not generic; ok
    v=L[1:,1:].ravel()
    return Counter(v.tolist())
s,t=int(sys.argv[2]),int(sys.argv[3])
best=[]
cs=range(1,q) if len(sys.argv)<5 else [int(x) for x in sys.argv[4:]]
seen=set()
for c in cs:
    if c in seen: continue
    seen.add(c); seen.add(int(NEG[c]))
    h=genhist(c,s,t)
    ok = min(h)>=1 and max(h)<=4
    if True: print(c,sorted(h.items()),'OK' if ok else '',flush=True)
print('done',q,s,t)
