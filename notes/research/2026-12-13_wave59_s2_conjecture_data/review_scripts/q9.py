import sys; sys.path.insert(0,'.')
from gf import *
from collections import Counter
F=GF(3,[1,0,1]); pts,idx,norm,inc=plane(F); N=len(pts)
import random
random.seed(1)
def apply(M,P):
    return norm(tuple(int(F.add[F.add[F.mul[M[r][0],P[0]],F.mul[M[r][1],P[1]]],F.mul[M[r][2],P[2]]]) for r in range(3)))
while True:
    M=[[random.randrange(9) for _ in range(3)] for _ in range(3)]
    try: perm=[idx[apply(M,P)] for P in pts]
    except Exception: continue
    if len(set(perm))<N: continue
    x=0;orb=[0]
    while True:
        x=perm[x]
        if x==0:break
        orb.append(x)
    if len(orb)==91: break
pos={pt:i for i,pt in enumerate(orb)}  # Z_91 labelling
res=Counter()
for d in (7,13):
    m=N//d  # index
    cosets=[[orb[(c+m*k)%N] for k in range(d)] for c in range(m)]
    for r in range(1,m):
        for comb in itertools.combinations(range(m),r):
            v=np.zeros(N,bool)
            for c in comb: v[cosets[c]]=True
            L=inc[:,v].sum(1)
            if L.min()>=1 and L.max()<=4: res[(d,int(v.sum()),tuple(np.bincount(L,minlength=5)[1:]))]+=1
print(res)
