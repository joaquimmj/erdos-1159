# sample random quartics over F_q from the FULL space, keep cap-4 blocking ones, normalize via normalize.py, check membership in indep hits
import sys, random, itertools, numpy as np
sys.argv=['x', sys.argv[1], '0']
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))  # normalize.py
import normalize as N
q=N.q; P=N.P
mons=[(i,j,4-i-j) for i in range(5) for j in range(5-i)]
M=np.array([[p[0]**e[0]*p[1]**e[1]*p[2]**e[2]%q for p in P] for e in mons])
I=np.array([[int(sum(a*b for a,b in zip(L,p))%q==0) for p in P] for L in P])
hits=set()
for line in open(f'i{q}.out'):
    if line.startswith('HIT'):
        t=line.split(); l=int(t[1][2:]); u=int(t[2][2:]); v=int(t[3][2:]); c=tuple(int(x) for x in t[4:]+[t[3]][:0]) if False else None
        cs=[int(t[4][2:])]+[int(x) for x in t[5:]]
        hits.add((l,u,v)+tuple(cs))
rng=np.random.default_rng(7); found=0; ok=0
for it in range(int(sys.argv[-1]) if False else 40):
    C=rng.integers(0,q,size=(200000,15))
    Z=(C@M % q)==0
    cnt=Z.astype(np.int32)@I.T
    good=np.where((cnt.min(1)>=1)&(cnt.max(1)<=4))[0]
    for g in good:
        f={mons[e]:int(C[g,e]) for e in range(15) if C[g,e]}
        r=N.normalize(f); assert r
        G,l=r
        key=(l,G.get((2,1,1),0),G.get((1,2,1),0),G.get((2,0,2),0),G.get((1,1,2),0),G.get((0,2,2),0),G.get((1,0,3),0),G.get((0,1,3),0),G.get((0,0,4),0))
        found+=1; ok+= key in hits
print("q",q,"random cap4 blocking quartics",found,"normal forms found in enumerated hit list",ok)
