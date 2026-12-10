# survivors of counting for (0,1,4)-sets with >=2 blocks in plane of order q
import sys
from math import comb, isqrt
def analyze(q, verbose=False):
    N=q*q+q+1; out=[]
    for v in range(13,3*q+5):
        if v%12 not in (1,4): continue
        r=(v-1)//3; t4=v*r//4
        Phi=v*v-(4*q+5)*v+4*N
        if Phi<0 or Phi%4: continue
        t0=Phi//4; u=N-v
        M1=t4*(q-3)
        D=comb(t4,2)-v*comb(r,2)   # pairs of blocks meeting off S
        M2=2*D                      # sum a(a-1)
        amin=max(0,-(-(v-q-1)//3)); amax=v//4
        S2=M2+M1  # sum a^2
        ok=True; why=[]
        # integer variance: for all k: sum (a-k)(a-k-1)>=0
        for k in range(amin,amax+1):
            if S2-(2*k+1)*M1+k*(k+1)*u<0: ok=False; why.append('int%d'%k); break
        # upper/lower bound
        if -(S2)+(amin+amax)*M1-amin*amax*u<0: ok=False; why.append('box')
        if M1<amin*u or M1>amax*u: ok=False; why.append('mean')
        tight=[k for k in range(amin,amax+1) if S2-(2*k+1)*M1+k*(k+1)*u==0]
        out.append((v,ok,t0,amin,amax,why,tight, M1/u if u else None))
    return out
if __name__=="__main__":
    for q in map(int,sys.argv[1:]):
        for row in analyze(q): print(q,row)
