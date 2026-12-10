import math, numpy as np
bad=[]
for q in list(range(5,100))+list(range(100,400,7)):
    if q%3==0: continue
    N=q*q+q+1
    lo=math.ceil((4*q+5)/2-math.sqrt(24*q+9)/2); hi=math.floor((4*q+5)/2+math.sqrt(24*q+9)/2)
    for s in range(lo,hi+1):
        for b in range(0,q+3):
            cmax=int(math.isqrt(N*(N+1)//s))+2
            c=np.arange(-b,cmax+1,dtype=object)
            R=N*b*(b+1)+s*c*(2*b+c+1)
            M=N*b+c*s
            Dm=((q+1)*M)//N
            ok=(Dm>=1)&(Dm*(Dm+1)>R)&(R<N*(N+1))
            if ok.any():
                i=int(np.nonzero(ok)[0][0]); bad.append((q,s,b,int(c[i])))
print(len(bad),bad[:20])
