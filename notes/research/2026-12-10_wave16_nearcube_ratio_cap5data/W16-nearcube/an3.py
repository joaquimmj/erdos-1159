from load import *
from collections import Counter
A=allsets()
for p in A:
    P,L=inc(p)
    stats=Counter(); viol=0; tot=0
    for S in A[p]:
        Ss=set(S); ld=loads(p,S); s=len(S)
        defect=[i for i in range(len(L)) if ld[i] in (2,3)]
        Lset=[set(l) for l in L]
        nonclean=set()
        for i in defect: nonclean|=Lset[i]
        mn=10**9
        for li in range(len(L)):
            if ld[li]!=1: continue
            P0=[j for j in L[li] if j in Ss][0]
            bad=sum(1 for X in L[li] if X!=P0 and X in nonclean)
            clean=p-bad
            if s<=2*p and clean> s-p-1: viol+=1
            mn=min(mn,bad); tot+=1
        stats[(s,mn, 2*p+1-s)]+=1
    print(p,'violations',viol,'of',tot); 
    for k in sorted(stats): print('  s,minbad,2p+1-s',k,stats[k])
