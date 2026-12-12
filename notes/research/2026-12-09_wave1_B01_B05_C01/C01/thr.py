import math
def Dd(d): return sum((-1)**j/math.factorial(j) for j in range(d+1))
def ok(L,d,k): # L = ln q
    lhs=L+k*math.log(Dd(d))
    rhs=d*k*math.log(2)+math.log(k*(d-1)/2+1)+math.log(math.exp(L/2)+2) if L<1400 else d*k*math.log(2)+math.log(k*(d-1)/2+1)+L/2
    return L> math.log(d*(d-2)*k*(k-1)+2) and lhs>rhs
for d in [3,5,7]:
    for e in [6,10,20,50,100,1000]:
        L=e*math.log(10)
        k=0
        while ok(L,d,k+1): k+=1
        print("d",d,"q=1e%d"%e,"ThmA kmax",k," k/lnq=%.3f"%(k/L), "asymp %.3f"%(1/(2*math.log(2**d/Dd(d)))), "upper %.3f"%(2/math.log(1/Dd(d))))
