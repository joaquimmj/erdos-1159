# Two-valued multiplicity method: mu = b + c*1_S. Lines L with V_L=b(q+1)+c n_L > d are forced
# components. Contradiction iff exists d < min(V_threshold, #forced) with binom(d+2,2) > sum binom(mu+1,2).
# Equivalently D=d+1 <= min(u,x) and D(D+1) > R = N b(b+1) + s c(2b+c+1).
import sys, math
from fractions import Fraction as Fr
def best_gain(q, s, xfun, ks, bmax=None):
    N=q*q+q+1; best=None
    bmax = bmax or 2*q+5
    for k in ks:
        x = xfun(k)
        if x<=0: continue
        for b in range(0,bmax):
            for c in range(-b, 3*q+5):   # c<0: family n<=k ; c>0: n>=k
                u = b*(q+1)+c*k
                D = min(u,x)
                if D<=0: continue
                R = N*b*(b+1) + s*c*(2*b+c+1)
                g = D*(D+1)-R
                if best is None or g>best[0]: best=(g,k,b,c,D,R)
    return best
def cantelli(q,s,k,up=True):
    N=q*q+q+1; m=Fr(s*(q+1),N); var=Fr(q*s*(N-s),N*N)
    r = (k-m) if up else (m-k)
    if r<=0: return N
    return math.floor(N*var/(var+r*r))
if __name__=="__main__":
    for q in [5,7,9,11,13,17,19,23,29,31]:
        N=q*q+q+1; worst=None
        for s in range(q+2, 4*(q+1)):
            for up in (True,False):
                ks = range(1,8)
                b = best_gain(q,s,lambda k: cantelli(q,s,k,up), ks, bmax=q+3)
                # restrict sign of c consistent with direction
                if worst is None or b[0]>worst[0]: worst=(b[0],s,up,b)
        print(q, worst, flush=True)
