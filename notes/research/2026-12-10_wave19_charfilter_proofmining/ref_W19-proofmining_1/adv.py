import random,sys
from geom import pg,incidence
from localext import ok
def construct(lines,A,B,li):
    LS=[set(L) for L in lines]; K=set(A)|set(B); A=set(A)
    meetK=[j for j,L in enumerate(LS) if L&K]
    needed=[j for j in meetK if not (LS[j]&A)]
    a_cnt={j:len(LS[j]&A) for j in meetK}
    free=[j for j in range(len(LS)) if not (LS[j]&K)]
    lstar=free[li%len(free)]
    meet=lambda j,k:(LS[j]&LS[k]).pop()
    D={meet(j,lstar) for j in needed}
    removed={meet(j,lstar) for j in meetK if a_cnt[j]==4}&D
    D-=removed
    rec=[j for j in needed if LS[j]&removed]
    big=[j for j in meetK if a_cnt[j]>=3]
    W={meet(j,k) for j in rec for k in big if k!=j}
    lss=[j for j in free if j!=lstar and not (LS[j]&W)]
    if rec:
        if not lss: return None,len(W)
        l2=random.choice(lss)
        for j in rec: D.add(meet(j,l2))
    return A|D,len(W)
q=int(sys.argv[1]); random.seed(q)
F,pts,lines,idx=pg(q); n=len(pts)
fails=0;tot=0;maxW=0
for t in range(int(sys.argv[2])):
    L=random.choice(lines); A=random.sample(L,4)
    k=random.choice([0,1,2])  # extra A points
    off=[x for x in range(n) if x not in L]
    ex=random.sample(off,k)
    if k==2 and random.random()<0.5:
        # make a 3-line: third point on line through ex[0] and an A point
        a=A[0]; l=[LL for LL in lines if a in LL and ex[0] in LL][0]
        c=[x for x in l if x not in L and x!=ex[0]]; ex[1]=random.choice(c)
    AA=A+ex
    rest=[x for x in range(n) if x not in AA]
    B=random.sample(rest,6-len(AA))
    if any(len(set(LL)&set(AA))>=5 for LL in lines): continue
    tot+=1
    S,w=construct(lines,AA,B,random.randrange(1000)); maxW=max(maxW,w)
    if S is None or not ok(lines,set(AA)|set(B),S,AA,B): fails+=1
print(q,'tot',tot,'fails',fails,'maxW',maxW)
