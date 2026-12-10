from math import gcd, isqrt
import sympy
def analyze(q):
    N=q*q+q+1; out=[]
    for v in range(13,3*q+5):
        if v%12 not in (1,4): continue
        Phi=v*v-(4*q+5)*v+4*N
        if Phi<0 or Phi%4: continue
        t0=Phi//4; u=N-v; t4=v*(v-1)//12; r=(v-1)//3
        M1=t4*(q-3); M2=t4*(t4-1)-v*r*(r-1); S2=M2+M1
        amin=max(0,-(-(v-q-1)//3)); amax=v//4
        if M1<amin*u or M1>amax*u: continue
        k=M1//u
        if S2-(2*k+1)*M1+k*(k+1)*u<0: continue
        if -S2+(amin+amax)*M1-amin*amax*u<0: continue
        tight=[kk for kk in range(amin,amax+1) if S2-(2*kk+1)*M1+kk*(kk+1)*u==0]
        # explicit A2 check
        eps=q%3
        if eps==1: A2 = t0*t0-(4*q+5)*t0+4*u>=0 and t0*(q+1)>=u
        else: A2 = t0*t0-(6*q+7)*t0+10*u>=0 and t0*(q+1)>=2*u
        out.append((v,t0,tight,amin,amax,A2))
    return out
pp=[q for q in range(5,1500) if gcd(q,6)==1 and sympy.factorint(q).__len__()==1]
for q in pp:
    for (v,t0,tight,amin,amax,A2) in analyze(q):
        if tight or not A2: print(q,'v',v,'t0',t0,'tight',tight,'amin',amin,'amax',amax,'A2',A2, 'j=',(3*q+4-v)/3)
