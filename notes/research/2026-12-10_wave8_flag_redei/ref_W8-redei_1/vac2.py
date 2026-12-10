from fractions import Fraction as F
import math
def isp(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
last=None
for p in range(5,400):
    if not isp(p): continue
    N=p*p+p+1
    win=[s for s in range(4*p+10) if s*s-(4*p+5)*s+4*N<=0]
    bad=[]
    for s in win:
        for w in range(1,5):
            e=s-w-p
            if e<0 or s>=3*p+3-2*w: continue
            bound=(p+1-w)*(F(2,3)*(s-p-1)-max(w-2,0))
            if bound>e*(e-1): bad.append((s,w))
    if bad: last=p; 
    if p>40 and bad: print(p,bad)
print("last",last)
