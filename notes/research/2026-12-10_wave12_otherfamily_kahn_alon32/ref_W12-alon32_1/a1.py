import itertools
from gf import pg
from math import factorial
for q in [3,4,5]:
    pts,L=pg(q); n=len(pts)
    ptl=[[] for _ in range(n)]
    for j,l in enumerate(L):
        for i in l: ptl[i].append(j)
    ell=L[0]; O=ell[0]
    others=[j for j in ptl[O] if j!=0]
    choices=[[i for i in L[j] if i!=O] for j in others]
    cnt=0;tot=0
    for T in itertools.product(*choices):
        B=set(ell)-{O}|set(T); tot+=1
        load=[len(B&set(l)) for l in L]
        if min(load)>0 and all(any(load[k]==1 for k in ptl[x]) for x in B): cnt+=1
    print(q,tot,cnt,"bound",q**q-q*factorial(q))
