from fractions import Fraction as F
import math
fails=[]
for q in range(5,400):
    N=q*q+q+1
    for b in range(0, (3*(q+1))//2+1):
        lb=F(N - b*(q+1)) + F(b*(b-1),4)
        eps=F(3*(q+1),2)-b
        if lb < F(2,9)*(eps+1)**2: fails.append((q,b))
qs=sorted(set(q for q,b in fails)); print('q with failures', qs[:30], max(qs) if qs else None)
# window survival counts
def f(q,s): return -(s*s-(4*q+5)*s+4*(q*q+q+1))//2
for q in [5,7,8,11,13]:
    surv=[]
    for s in range(1,4*q):
        fs=f(q,s)
        if fs<0: continue
        if (s-(1-q))%3==0: ok = fs>=min(2*q-2, q+math.sqrt(q)+1)
        elif (s-1)%3==0: ok = fs*(q-1)>=q*q+q+1-s
        else: ok = 3*fs>=4*q-4
        if fs<q-1: ok=False
        if ok: surv.append(s)
    print(q, surv[0], surv[-1], len(surv), [s for s in range(surv[0],surv[-1]+1) if s not in surv])
