import random, math
def Dd(d): return sum((-1)**j/math.factorial(j) for j in range(d+1))
random.seed(1)
for (q,d) in [(1013,3),(2003,3),(1019,5),(1013,4)]:
    for k in [1,2,3,4,6]:
        res=[]
        for trial in range(20):
            u=random.randrange(1,q)
            V=set((pow(x,d,q)+u*x)%q for x in range(q))
            S=random.sample(range(q),k)
            N=sum(1 for w in range(q) if all(((w+s)%q) not in V for s in S))
            res.append(N/q)
        print(q,d,k,"mean N/q=%.4f"%(sum(res)/len(res)),"D^k=%.4f"%(Dd(d)**k), "min=%.4f"%min(res))
# theorem threshold
def ok(q,d,k):
    return q-1> d*(d-2)*k*(k-1) and q*Dd(d)**k > (2**(d*k)-1)*(k*(d-1)/2+1)*(math.sqrt(q)+2)
for d in [2,3,5]:
    for e in [6,10,20,50,100,1000]:
        q=10.0**e
        k=1
        while ok(q,d,k+1): k+=1
        print("d",d,"q=1e%d"%e,"Thm A: no blocking with |S|<=",k if ok(q,d,1) else 0," ratio k/lnq=%.3f"%(k/math.log(q)), "asymp const %.3f"%(1/(2*math.log(2**d/Dd(d)))), "upper const %.3f"%(2/math.log(1/Dd(d))))
