from fractions import Fraction as F
import math,sys
def check(q,v):
    N=q*q+q+1; r=(v-1)//3; t4=v*(v-1)//12; u=N-v
    Phi=v*v-(4*q+5)*v+4*N
    if Phi<0 or Phi%4: return ('Phi',Phi)
    S1=t4*(q-3); S2=t4*(t4-1)-v*r*(r-1)
    amin=max(0,-(-(v-q-1)//3)); amax=v//4
    if amin>amax: return ('empty',)
    if not(amin*u<=S1<=amax*u): return ('mean',amin,amax,F(S1,u))
    # sum (a-amin)(amax-a) = -S2' ... use sum a^2 = S2+S1
    A2=S2+S1
    box=-A2+(amin+amax)*S1-amin*amax*u
    if box<0: return ('box',box)
    for k in range(amin-1,amax+1):
        Q=A2-(2*k+1)*S1+k*(k+1)*u
        if Q<0: return ('Q',k,Q)
    tight=[k for k in range(amin-1,amax+1) if A2-(2*k+1)*S1+k*(k+1)*u==0]
    return ('ok',Phi//4,amin,amax,tight)
for q in [int(x) for x in sys.argv[1:]]:
    res=[(v,check(q,v)) for v in range(13,3*q+5) if v%12 in (1,4)]
    print(q,[ (v,c) for v,c in res if c[0]=='ok'])
