import math
from fractions import Fraction as Fr
def cantelli(q,s,k,up):
    N=q*q+q+1; m=Fr(s*(q+1),N); var=Fr(q*s*(N-s),N*N)
    r = (k-m) if up else (m-k)
    if r<=0: return N
    return math.floor(N*var/(var+r*r))
def scan(q,s,xfun,ks,bmax,cmax):
    N=q*q+q+1; best=None
    for k in ks:
      for up in (True,False):
        x=xfun(k,up)
        if x<=0: continue
        for b in range(0,bmax):
            crange = range(0,cmax) if up else range(-b,1)
            for c in crange:
                u=b*(q+1)+c*k
                D=min(u,x)
                if D<=0: continue
                R=N*b*(b+1)+s*c*(2*b+c+1)
                g=D*(D+1)-R
                if best is None or g>best[0]: best=(g,k,up,b,c,D,R)
    return best
if __name__=="__main__":
    import sys
    for q in [5,7,9,11,13,17,19,23,29,31,37,43]:
        worst=None
        for s in range(q+2, 4*(q+1)):
            b=scan(q,s,lambda k,up: cantelli(q,s,k,up), range(0,9), q+3, 3*q)
            if worst is None or b[0]>worst[0]: worst=(b[0],s,b)
        print(q, worst, flush=True)
