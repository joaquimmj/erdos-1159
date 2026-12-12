import itertools
def Wc(x,z,p): return (((pow(x%p,p)+pow(z%p,p)-pow((x+z)%p,p))//p)%p)
for p in [3]:
    P=[(a,b) for a in range(p) for b in range(p)]
    seen={}; diff=0; groups=0
    for mask in range(1<<len(P)):
        U=[P[i] for i in range(len(P)) if mask>>i&1]
        n=tuple(sum(1 for (a,b) in U if (b-a*y-c)%p==0) for y in range(p) for c in range(p))
        D=tuple(sum(Wc(b,-a*y,p) for (a,b) in U if (b-a*y-c)%p==0)%p for y in range(p) for c in range(p))
        seen.setdefault(n,set()).add(D)
    print(p,"distinct n",len(seen),"n with >1 D:",sum(1 for v in seen.values() if len(v)>1))
