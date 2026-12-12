import random
from chk import *
def secs(S,p): return [sum(1 for P in S if onl(P,l,p)) for l in allpts(p)]
random.seed(2)
for p in [5,7]:
    ns=0
    while ns<12:
        S=random.sample(allpts(p),random.randint(p+1,2*p))
        pts=allpts(p)
        for l in pts:
            if not any(onl(P,l,p) for P in S): S.append(random.choice([X for X in pts if onl(X,l,p)]))
        sc=secs(S,p)
        if min(sc)<1: continue
        C=max(sc); r=full(S,p,C)
        if not r: continue
        ns+=1
        if False in r: print(p,'C',C,'|S|',len(set(S)),len(S),r.count(False),len(r))
