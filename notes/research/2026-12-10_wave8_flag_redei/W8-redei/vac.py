import math
from fractions import Fraction as F
def window(p):
    N=p*p+p+1
    return [s for s in range(0,4*p+10) if s*s-(4*p+5)*s+4*N<=0]
def primes(n): return [q for q in range(5,n) if all(q%d for d in range(2,int(q**.5)+1))]
bad={}
for p in primes(400):
    for s in window(p):
        for w in range(1,5):
            e=s-w-p
            if e<0 or s>=3*p+3-2*w: continue
            lhs=(p+1-w)*(F(2,3)*(s-p-1)-max(w-2,0))
            if lhs>e*(e-1): bad.setdefault(p,[]).append((s,w))
for p in sorted(bad): print(p, len(bad[p]), bad[p][:6], 'window',window(p)[0],window(p)[-1])
print("last p with possibly non-vacuous Delta:", max(bad))
