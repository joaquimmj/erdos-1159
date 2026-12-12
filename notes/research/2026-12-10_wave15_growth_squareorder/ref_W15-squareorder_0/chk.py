import sys
from collections import Counter
W=sys.argv[1]
for q,wf,df in [(25,W+'/wit_Q25_C5_k7_m1.txt',W+'/D25.txt'),(49,W+'/wit_Q49_C6_k19_m1.txt',W+'/D49.txt')]:
    N=q*q+q+1
    D=list(map(int,open(df).read().split())); S=set(map(int,open(wf).read().split()))
    assert len(D)==q+1
    diffs=Counter((a-b)%N for a in D for b in D if a!=b)
    assert len(diffs)==N-1 and set(diffs.values())=={1}
    spec=Counter(sum(((d+s)%N) in S for d in D) for s in range(N))
    print(q,len(S),sorted(spec.items()))
