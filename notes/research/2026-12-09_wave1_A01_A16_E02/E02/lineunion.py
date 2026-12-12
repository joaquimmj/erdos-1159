import numpy as np, math, sys
from pgfast import incidence
# min k such that union of R-parts of k random lines (added one by one, dual-arc not enforced) blocks all lines meeting R
for q in [int(x) for x in sys.argv[1].split(",")]:
    L=incidence(q); N=L.shape[0]
    res=[]
    for s in range(int(sys.argv[2])):
        rng=np.random.default_rng(q*31+s)
        inR=rng.random(N)<0.5
        meets=inR[L].any(1)
        # point->lines
        PL=[[] for _ in range(N)]
        for l in range(N):
            for x in L[l]: PL[x].append(l)
        blocked=np.zeros(N,bool)
        order=rng.permutation(N); k=0
        for l in order:
            k+=1
            for x in L[l]:
                if inR[x]: blocked[PL[x]]=True
            if blocked[meets].all(): break
        res.append(k)
    print(q, "k*=",res, "mean",np.mean(res), "2log2q=",round(2*math.log2(q),2), "k*/log2q=",round(np.mean(res)/math.log2(q),2),flush=True)
