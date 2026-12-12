import random
from chk import *
def secs(S,p): return [sum(1 for P in S if onl(P,l,p)) for l in allpts(p)]
random.seed(2)
for p in [5,7,11,13]:
    tot=bad=0;ns=0
    while ns<12:
        S=random.sample(allpts(p),random.randint(p+1,2*p))
        pts=allpts(p)
        # make blocking: add random point on each empty line
        for l in pts:
            if not any(onl(P,l,p) for P in S): S.append(random.choice([X for X in pts if onl(X,l,p)]))
        sc=secs(S,p)
        if min(sc)<1: continue
        C=max(sc); r=full(S,p,C)
        if not r: continue
        ns+=1; tot+=len(r); bad+=r.count(False)
    print('random blocking p',p,'cases',tot,'fail',bad)
