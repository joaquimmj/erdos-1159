import sympy as sp
q,s,a=sp.symbols('q s a')
N=q**2+q+1; r=s-a
l2=a*(a-1)/2; l1=a*(q+2-a); l0=N-l1-l2
Psi=4*r*(q+1)-r*(r-1)-6*l2-4*l0
Dmax=-sp.Rational(1,2)*(s**2-(4*q+5)*s+4*N)
print(sp.expand(Psi-(-6*a**2+(2*s+4)*a+2*Dmax)))
# numeric: max a allowed for each q (over s in window), condition 6a^2-(2s+4)a-8Dmax<=0
import math
for Q in [13,31,101,1009,10007,100003]:
    best=0
    lo=math.ceil((4*Q+5-math.sqrt(24*Q+9))/2); hi=math.floor((4*Q+5+math.sqrt(24*Q+9))/2)
    for S in range(lo,hi+1):
        D=-(S*S-(4*Q+5)*S+4*(Q*Q+Q+1))/2
        amax=((2*S+4)+math.sqrt((2*S+4)**2+192*D))/12
        best=max(best,amax)
    print(Q, 'max arc in cap-4 set <=',round(best,1),' ratio',round(best/Q,4), ' (2Q/3 + sqrt(6Q)/3=%.1f)'%(2*Q/3+math.sqrt(6*Q)/3))
