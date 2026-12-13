from fractions import Fraction as F
import math, random
def bestK(q,C):
    best=-1
    for r in range(2,q+3):
        K=0
        while q+1+(K+1)*(r-1)<=C*r and q+1-(K+1)*(r-1)>=r: K+=1
        if q+1<=C*r and q+1>=r: best=max(best,K)
    return best
qs=[5,7,8,9,11,13,17,27,49,101,307,1009,10007]
for C in range(3,9): print(C,[bestK(q,C) for q in qs], "large-q pred", (C-1)//2)
# corollary (b): C=4,K=1 range vs moment interval
for q in [5,7,9,11,13,17,27,49,101,1009]:
    N=q*q+q+1
    rs=[r for r in range(2,q+3) if q+r<=4*r and q+2-r>=r]
    lo,hi=N/max(rs),N/min(rs)
    m=math.sqrt(6*q+9/4); ml,mh=2*q+2.5-m,2*q+2.5+m
    print(f"q={q} survivors k in [{lo:.2f},{hi:.2f}]  moment [{ml:.2f},{mh:.2f}]  contains={lo<=ml and mh<=hi} centre_in={lo<=2*q+2.5<=hi} frac_covered={(min(hi,mh)-max(lo,ml))/(mh-ml):.2f}")
# Lemma 2 constructive check, own implementation, abstract coords
def step(x0,A,T,r,c):
    n=len(x0); val=sum(ci*xi for ci,xi in zip(c,x0)); tgt=math.ceil(val)
    if tgt==val: return x0,A,T
    for j in range(n):
        if j not in A and c[j]>0:
            x=list(x0); x[j]=F(1); return x,A|{j},T-{j}
    for j in A:
        if c[j]<0:
            x=list(x0); x[j]=F(1,r); return x,A-{j},T
    R=[j for j in range(n) if j not in A and j not in T and c[j]!=0]
    R.sort(key=lambda j:-abs(c[j])); Tp=R[:r-1]
    x=list(x0)
    for j in Tp: x[j]=F(0)
    return x,A,T|set(Tp)
bad=0
for it in range(20000):
    n=random.randint(3,12); r=random.randint(2,6)
    A=set(random.sample(range(n),random.randint(0,n//3)))
    rest=[j for j in range(n) if j not in A]
    T=set(random.sample(rest,random.randint(0,len(rest)//2)))
    x0=[F(1) if j in A else F(0) if j in T else F(1,r) for j in range(n)]
    c=[random.randint(-5,5) for _ in range(n)]
    x,A2,T2=step(x0,A,T,r,c)
    ok = sum(ci*xi for ci,xi in zip(c,x))>=math.ceil(sum(ci*xi for ci,xi in zip(c,x0)))
    # type bookkeeping: a increases by <=1 and b by <=1 block of r-1
    da=len(A2)-len(A); dT=len(T2)-len(T)
    okt = (da<=1) and (dT<=r-1) and not (da==1 and dT>0)
    if not (ok and okt): bad+=1
print("lemma2 random failures",bad)
