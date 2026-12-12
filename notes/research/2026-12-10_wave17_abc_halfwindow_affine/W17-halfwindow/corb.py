import sys
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-nearcube')
from load import *
from collections import Counter
A=allsets()
for p in A:
    P,L=inc(p); Lset=[set(l) for l in L]
    st=Counter()
    for S in A[p]:
        Ss=set(S); ld=loads(p,S); s=len(S); d=s-p-1
        if s>2*p: continue
        nonclean=set()
        for i in range(len(L)):
            if ld[i] in (2,3): nonclean|=Lset[i]
        cleanout=sum(1 for x in range(len(P)) if x not in Ss and x not in nonclean)
        mn=min(sum(1 for X in L[li] if X not in Ss and X not in nonclean) for li in range(len(L)) if ld[li]==1)
        mx=max(sum(1 for X in L[li] if X not in Ss and X not in nonclean) for li in range(len(L)) if ld[li]==1)
        st[(s,d,d%3,cleanout,mx)]+=1
    print(p,dict(st))
