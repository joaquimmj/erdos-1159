import math
def f(s,q): return -(s*s-(4*q+5)*s+4*(q*q+q+1))/2
def table(q, prime=True, sw=True):
    lo=math.ceil(((4*q+5)-math.sqrt(24*q+9))/2); hi=math.floor(((4*q+5)+math.sqrt(24*q+9))/2)
    out=[]
    for s in range(lo,hi+1):
        F=f(s,q)
        if F<0: continue
        cls = 'A(1-q)' if (s-(1-q))%3==0 else ('B(1)' if (s-1)%3==0 else 'C(q+1)')
        N=q*q+q+1
        need=q-1
        if cls=='A(1-q)': need=max(q+1, 1.5*(q+1) if prime else min(2*q-2,q+math.sqrt(q)+1))
        if cls=='B(1)':
            need=max(q-1,(N-s)/(q-1))
            if sw and prime:
                eps=0
                while (2/9)*(eps+1)**2<=s: eps+=1
                need=max(need,1.5*(q+1)-eps)
        if cls=='C(q+1)': need=max(q-1,(4*q-4)/3)
        out.append((s,F,cls,need,F>=need))
    return lo,hi,out
import sys
for q in [int(x) for x in sys.argv[1:]]:
    lo,hi,out=table(q)
    ok=[s for s,F,c,n,b in out if b]; ex=[(s,c) for s,F,c,n,b in out if not b]
    lo0=[s for s,F,c,n,b in out if F>=0]
    print(q,'Boros window',min(lo0),max(lo0),'#',len(lo0),'| surviving',len(ok),'min',min(ok),'max',max(ok),'| excluded',ex)
