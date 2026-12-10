from fractions import Fraction as F
import math
def minsq(n,S): m=S//n; r=S-m*n; return r*(m+1)**2+(n-r)*m*m
def maxsq(n,S,lo,hi):
    # extremes: k at hi, rest at lo, one middle
    if hi==lo: return n*lo*lo
    k=(S-n*lo)//(hi-lo); rem=S-n*lo-k*(hi-lo)
    if k==n: return n*hi*hi
    return k*hi*hi+lo*lo*(n-k-1)+(lo+rem)**2
for q in [7,13,19,31,37,43,61,67,73,79,97,103,109,127,139,151,157,163,181,193,199,211,223,229]:
    N=q*q+q+1; s=2*q+3; T=N*(q*q+4*q+1)//9
    S1=4*N//3; R1=(q-3)*N//3
    lo_in=(q+3)//2  # minimal: 2y-q-1>=1
    hi_in=(2*q+2)//3; lo_out=1; hi_out=(q+2)//3
    mn=minsq(s,S1)+minsq(N-s,R1); mx=maxsq(s,S1,lo_in,hi_in)+maxsq(N-s,R1,lo_out,hi_out)
    print(q, 'need',T,'min',mn,'max',mx,'slack_low',T-mn,'parity_ok',(T-S1-R1)%2==0, 'meanin',round(S1/s,3),(lo_in,hi_in))
