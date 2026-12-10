# Degenerate case (r<=0): success needs D<=m=(q+1)M/N and D(D+1)>R. Check whether any (b,c) with integer D exists.
import math
from fractions import Fraction as F
bad=[]
for q in range(5,400):
    if q%3==0: continue
    N=q*q+q+1
    lo=math.ceil((4*q+5)/2-math.sqrt(24*q+9)/2); hi=math.floor((4*q+5)/2+math.sqrt(24*q+9)/2)
    for s in range(lo,hi+1):
        for b in range(0,q+3):
            c=-b
            while True:
                if not(b==0 and c==0):
                    R=N*b*(b+1)+s*c*(2*b+c+1)
                    if R>=N*(N+1) and c>0: break
                    M=N*b+c*s
                    m=F((q+1)*M,N)
                    Dm=math.floor(m)
                    if Dm>=1 and Dm*(Dm+1)>R: bad.append((q,s,b,c,Dm,R))
                c+=1
                if c>4*q*q: break
print(len(bad), bad[:10])
