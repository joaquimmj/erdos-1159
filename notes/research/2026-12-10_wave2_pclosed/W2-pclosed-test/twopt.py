import random,sys
from fol import *
q=int(sys.argv[1]); F=Field(q); pts,idx,lines=pg(F); N=len(pts)
ptl=[[li for li,L in enumerate(lines) if i in L] for i in range(N)]
random.seed(1); bad=0; tested=0
for trial in range(int(sys.argv[2])):
    S=set(random.sample(range(N),random.randint(q+3,2*q+q//2)))
    cnt=[sum(1 for i in L if i in S) for L in lines]
    if min(cnt)==0: continue
    # random partial minimization down to size <= bound
    order=list(S); random.shuffle(order)
    for i in order:
        if len(S)<=int(sys.argv[3]): break
        if all(cnt[l]>=2 for l in ptl[i]):
            S.remove(i)
            for l in ptl[i]: cnt[l]-=1
    s=len(S)
    if s-q-1>=q: continue
    rem=[i for i in S if all(cnt[l]>=2 for l in ptl[i])]
    for a in range(len(rem)):
        for b in range(a+1,len(rem)):
            R1,R2=rem[a],rem[b]; tested+=1
            l=[li for li in ptl[R1] if R2 in lines[li]][0]
            if cnt[l]==2:
                bad+=1; break
print('pairs tested',tested,'bad',bad)
