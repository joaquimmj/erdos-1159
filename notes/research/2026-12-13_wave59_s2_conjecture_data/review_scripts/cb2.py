import random,sys
from cb import *
# (a) cubic moments at q=5 ; (b) boundary k=2d+2 for conics q=7 with 6 points on a conic
q,A,M,inv,neg=gf(5,1); P=points(q,M); random.seed(7)
for t in range(2):
    l=random.choice(P); onl=[x for x in P if A[A[M[l[0],x[0]],M[l[1],x[1]]],M[l[2],x[2]]]==0]
    S=set(random.sample(onl,5+t)) 
    while len(S)<11: S.add(random.choice(P))
    S=list(S); L=lhs(S,3,7,q,A,M); R=[rhs(S,P,3,k,q,A,M) for k in range(1,8)]
    print('q5 cubic',[L[k]==R[k-1] for k in range(1,8)],flush=True)
q,A,M,inv,neg=gf(7,1); P=points(q,M)
conic=[x for x in P if (x[0]*x[0]-x[1]*x[2])%7==0]
S=random.sample(conic,6)
L=lhs(S,2,6,q,A,M); R=[rhs(S,P,2,k,q,A,M) for k in range(1,7)]
print('q7 6 points on conic, k=1..6:',[L[k]==R[k-1] for k in range(1,7)])
# (c) rank criterion at q=27 for cubics and conics, random + clustered subsets
q,A,M,inv,neg=gf(3,3); P=points(q,M); mism=0; defect=0; n=0
for d in (2,3):
  for t in range(150):
    k=random.randint(d+2,2*d+1)
    l=random.choice(P); onl=[x for x in P if A[A[M[l[0],x[0]],M[l[1],x[1]]],M[l[2],x[2]]]==0]
    c=random.randint(0,k)
    T=set(random.sample(onl,c))
    while len(T)<k: T.add(random.choice(P))
    T=list(T); rk=rank(monvals(T,d,M).tolist(),q,A,M,inv,neg)
    js=[sum(1 for x in T if A[A[M[ll[0],x[0]],M[ll[1],x[1]]],M[ll[2],x[2]]]==0) for ll in P]
    j=max(js); pred=k if j<d+2 else d+1+(k-j)
    n+=1; defect+= pred<k; mism+= pred!=rk
print('q27 rank criterion: n',n,'defective',defect,'mismatch',mism)
