# Verify Theorem A: any successful two-valued parameter (b,c,k,D) with D<=u, D(D+1)>R
# has D+1/2 > E_+ = (X + sqrt(X^2 - X - q^2 - q))/2, X = Cantelli bound (real), provided s>=C^2 (b=0 case) .
import math
from fractions import Fraction as Fr
bad=0; tot=0; mingap=1e9
for q in [11,13,17,19,23,29,31,37]:
    N=q*q+q+1
    for s in range(q+2, min(6*(q+1), (N-(q+2)**2//2))):
        mbar=s*(q+1)/N; var=q*s*(N-s)/N**2
        for k in range(0,9):
            for up in (True,False):
                r=(k-mbar) if up else (mbar-k)
                if r<=0: continue
                X=N*var/(var+r*r)
                disc=X*X-X-q*q-q
                Ep=(X+math.sqrt(disc))/2 if disc>=0 else None
                for b in range(0,q+3):
                    for c in (range(0,2*q+4) if up else range(-b,1)):
                        u=b*(q+1)+c*k
                        R=N*b*(b+1)+s*c*(2*b+c+1)
                        D=(math.isqrt(4*R+1)-1)//2+1   # least D with D(D+1)>R
                        if D>u: continue
                        tot+=1
                        if D> X: continue   # cannot have |L|>=D anyway
                        # success possible only if D+1/2>Ep
                        if Ep is None or D+0.5<=Ep:
                            if not (b==0 and s<k*k): bad+=1; print("VIOL",q,s,k,up,b,c,D,X,Ep)
                        else: mingap=min(mingap, X-D)
print("checked",tot,"violations",bad,"min (X - D) over potentially successful params",mingap)
