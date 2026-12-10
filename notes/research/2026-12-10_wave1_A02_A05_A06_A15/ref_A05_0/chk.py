from math import sqrt,ceil
from fractions import Fraction as F
# corollary check: for all q (3∤q, 5..60), all s in Boros window, the case bound implies f>=q-1 or s excluded
for q in range(2,60):
    if q%3==0: continue
    N=q*q+q+1
    for s in range(1,4*q+5):
        f2=-(s*s-(4*q+5)*s+4*N)
        if f2<0 or f2%2: continue
        f=f2//2
        r=s%3
        if r==1%3 and s>3*q:
            lb=ceil(F(N-s,q-1))
            print("q",q,"s",s,"caseB s>3q f",f,"lb",lb,"f>=q-1?",f>=q-1, "excluded" if f<lb else "")
# Prop V
bad=[]
for q in range(5,200):
    N=q*q+q+1
    for b in range(0,(3*(q+1))//2+1):
        lhs=F(N-b*(q+1))+F(b*(b-1),4)
        eps=F(3*(q+1),2)-b
        if lhs< F(2,9)*(eps+1)**2: bad.append((q,b))
print("PropV fails:",sorted(set(x[0] for x in bad)))
