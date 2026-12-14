from sympy import primerange, factorint, divisors, isprime
import math
def row(a,b):
    n=e10=esq=pr=0
    for p in primerange(a,b):
        N=p*p+p+1; n+=1
        f=factorint(N); 
        if isprime(N) or (N%3==0 and isprime(N//3)): pr+=1
        ds=divisors(N)
        if not any(10<=d<=N//10 for d in ds): e10+=1
        s=math.sqrt(p)
        if not any(s<=d<=N/s for d in ds): esq+=1
    return n,pr/n,e10/n,esq/n
for a,b in [(10,100),(100,1000),(1000,10000),(10000,100000)]: print(a,b,row(a,b),flush=True)
print([p for p in [5,17,41,59,71,89,101,131] if not any(2<=m<=2*p+2 for m in divisors(p*p+p+1))])
for q in [27,243,81,9]: print(q,factorint(q*q+q+1))
