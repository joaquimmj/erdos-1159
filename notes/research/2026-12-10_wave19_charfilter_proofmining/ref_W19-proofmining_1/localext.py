# Constructive proof check of the Local Extension Lemma.
import random,itertools,sys
from geom import pg,incidence
def construct(q,lines,pl,A,B):
    n=len(pl); LS=[set(L) for L in lines]; K=set(A)|set(B); A=set(A); B=set(B)
    meetK=[j for j,L in enumerate(LS) if L&K]
    needed=[j for j in meetK if not (LS[j]&A)]
    a_cnt={j:len(LS[j]&A) for j in meetK}
    free=[j for j in range(len(LS)) if not (LS[j]&K)]
    lstar=free[0]
    def meet(j,k): return (LS[j]&LS[k]).pop()
    D={meet(j,lstar) for j in needed}
    four=[j for j in meetK if a_cnt[j]==4]
    removed={meet(j,lstar) for j in four}&D
    D-=removed
    recover=[j for j in needed if (LS[j]&removed)]
    bad=set()
    big=[j for j in meetK if a_cnt[j]>=3]
    for j in recover:
        for k in big:
            if k!=j: bad.add(meet(j,k))
    lss=[j for j in free if j!=lstar and not (LS[j]&bad)]
    if recover:
        if not lss: return None
        l2=lss[0]
        for j in recover: D.add(meet(j,l2))
    S=A|D
    return S
def ok(lines,K,S,A,B):
    if S&set(B) or not set(A)<=S: return False
    for L in lines:
        L=set(L)
        if L&K:
            c=len(L&S)
            if c<1 or c>4: return False
    return True
if __name__=='__main__':
    random.seed(1)
    for q in (7,8,9,11,13,16,17,19,23):
        F,pts,lines,idx=pg(q); n=len(pts); pl=incidence(lines,n)
        fails=0; tot=0; nofree=0
        for trial in range(300):
            m=random.randint(1,6)
            # with prob 1/2 force 4 collinear in-points
            if m>=4 and random.random()<0.5:
                L=random.choice(lines); A=random.sample(L,4); rest=[x for x in range(n) if x not in A]
                extra=random.sample(rest,m-4); na=random.randint(0,len(extra)); A=A+extra[:na]; B=extra[na:]
            else:
                K=random.sample(range(n),m); na=random.randint(0,m); A=K[:na]; B=K[na:]
            if any(len(set(L)&set(A))>=5 for L in lines): continue
            tot+=1
            S=construct(q,lines,pl,A,B)
            if S is None or not ok(lines,set(A)|set(B),S,A,B): fails+=1
        print(q,'trials',tot,'construction failures',fails,flush=True)
