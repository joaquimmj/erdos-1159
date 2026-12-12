from math import gcd, isqrt
from sympy import factorint
from fractions import Fraction as F
pp=[q for q in range(5,1500) if gcd(q,6)==1 and len(factorint(q))==1]
eq=[];notsurv_top=[]
for q in pp:
    N=q*q+q+1; eps=q%3
    for v in range(13,3*q+2):
        if v%12 not in (1,4): continue
        Phi=v*v-(4*q+5)*v+4*N
        if Phi<0 or Phi%4: continue
        t0=Phi//4; u=N-v; t4=v*(v-1)//12; r=(v-1)//3
        M1=t4*(q-3); S2=t4*(t4-1)-v*r*(r-1)+M1
        amin=max(0,-(-(v-q-1)//3)); amax=v//4
        if M1<amin*u or M1>amax*u: continue
        k=M1//u
        if S2-(2*k+1)*M1+k*(k+1)*u<0: continue
        if -S2+(amin+amax)*M1-amin*amax*u<0: continue
        # z-based: sum z = t0(q+1), sum z(z-1)=t0(t0-1)
        Z=t0*t0+(q-(2*eps+3)*(q+1))*t0+eps*(eps+3)*u
        if t0*(q+1)<eps*u or Z<0: continue
        if Z==0: eq.append((q,v,t0,eps))
print(eq)
