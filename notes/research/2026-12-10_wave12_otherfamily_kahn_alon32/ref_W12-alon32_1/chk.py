import random,sys
from gf import pg
q=7; pts,L=pg(q); n=len(pts)
Ls=[set(l) for l in L]
ptl=[[] for _ in range(n)]
for j,l in enumerate(L):
    for i in l: ptl[i].append(j)
def enum(R,C):
    Rs=set(R); found=set()
    # backtracking: choose first unblocked line, branch on point of R in it
    def rec(B,load):
        # cap check
        j=next((j for j in range(len(L)) if load[j]==0),None)
        if j is None:
            # minimal?
            if all(any(load[k]==1 for k in ptl[x]) for x in B):
                found.add(frozenset(B))
            return
        for x in L[j]:
            if x in Rs and x not in B:
                ok=all(load[k]<C for k in ptl[x])
                if not ok: continue
                for k in ptl[x]: load[k]+=1
                B.add(x); rec(B,load); B.remove(x)
                for k in ptl[x]: load[k]-=1
    rec(set(),[0]*len(L))
    return found
for s in map(int,sys.argv[1:]):
    rng=random.Random(7777*q+s)
    R=[i for i in range(n) if rng.random()<0.5]
    F=enum(R,4)
    from collections import Counter
    print(s,len(R),len(F),sorted(Counter(len(f) for f in F).items()),flush=True)
