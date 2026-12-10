import sys
from math import gcd, isqrt
def surv(q):
    N=q*q+q+1; res=[]
    for v in range(13,3*q+5):
        if v%12 not in (1,4): continue
        Phi=v*v-(4*q+5)*v+4*N
        if Phi<0 or Phi%4: continue
        u=N-v; t4=v*(v-1)//12; r=(v-1)//3
        M1=t4*(q-3); M2=t4*(t4-1)-v*r*(r-1); S2=M2+M1
        amin=max(0,-(-(v-q-1)//3)); amax=v//4
        if M1<amin*u or M1>amax*u: continue
        k=M1//u
        if S2-(2*k+1)*M1+k*(k+1)*u<0: continue
        if -S2+(amin+amax)*M1-amin*amax*u<0: continue
        res.append(v)
    return res
def isprime(n): return n>1 and all(n%d for d in range(2,isqrt(n)+1))
Q=int(sys.argv[1]); onlyprime=len(sys.argv)>2
for q in range(5,Q+1):
    if gcd(q,6)!=1: continue
    if onlyprime and not isprime(q): continue
    s=surv(q)
    small=[v for v in s if v<2*q]; big=[v for v in s if v>=2*q]
    print(q, q%12, 'small max', max(small) if small else None, 'ratio', round(max(small)/q**0.5,2) if small else None, 'big', [(v, v-3*q) for v in big])
