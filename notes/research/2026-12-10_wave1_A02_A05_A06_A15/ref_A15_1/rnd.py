from chk import *
import random,sys
random.seed(int(sys.argv[2]))
p=int(sys.argv[1]); P=pts(p); found=0; tries=0
while found<int(sys.argv[3]) and tries<20000:
    tries+=1
    # greedy random blocking set then minimalize
    S=set(); L={l:0 for l in P}
    order=P[:]; random.shuffle(order)
    while min(L.values())==0:
        unb=[l for l in P if L[l]==0]
        # choose point maximizing unblocked lines covered, with randomness
        cand=random.sample(P,min(len(P),15))
        best=max(cand,key=lambda z:sum(1 for l in unb if dot(z,l,p)==0)+random.random())
        S.add(best)
        for l in P:
            if dot(best,l,p)==0: L[l]+=1
    S=minimalize(list(S),p,P)
    if len(S)<=2*p and len(S)>p+1:
        found+=1
        print(analyse(S,p,'rand',full=(p<=11)),flush=True)
