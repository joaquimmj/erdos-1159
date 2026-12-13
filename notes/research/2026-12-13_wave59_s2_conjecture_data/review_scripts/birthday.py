import numpy as np,random
from pgrev import *
from collections import Counter
p=103; G=np.load("G.npy"); pts=points(p)
idx={tuple(v):i for i,v in enumerate(pts.tolist())}
seen=np.zeros(len(pts),bool); orbs=[]
imgs=[(g@pts.T%p).T for g in G]
def nrm(a):
    a=a.copy()
    for r in range(len(a)):
        for c in range(3):
            if a[r,c]: a[r]=a[r]*pow(int(a[r,c]),p-2,p)%p;break
    return a
imgsn=[nrm(m) for m in imgs]
for i in range(len(pts)):
    if seen[i]: continue
    o={idx[tuple(m[i].tolist())] for m in imgsn}
    for j in o: seen[j]=True
    orbs.append(o)
def t_of(v):
    x,y,z=v
    if x*y*z%p==0: return 'xyz0'
    return (x**3+y**3+z**3)*pow(x*y*z,p-2,p)%p
gen=[]
for o in orbs:
    if len(o)!=36: continue
    ts=frozenset(t_of(tuple(int(a) for a in pts[j])) for j in o)
    if 'xyz0' in ts or 3 in ts or any(pow(t,3,p)==27 for t in ts if t!='xyz0'): continue
    gen.append(ts)
print("orbit size dist",sorted(Counter(len(o) for o in orbs).items()))
c=Counter(gen); print("generic 36-orbits",len(gen),"pairs",len(c),"per-pair dist",sorted(Counter(c.values()).items()))
lab=[]; 
for k,v in c.items(): lab+= [k]*v
random.seed(5); N=200000; hit=0
for _ in range(N):
    d=random.sample(lab,7)
    if len(set(d))<7: hit+=1
print("P(some pair >=2 | 7 draws)",hit/N)
