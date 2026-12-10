import math
from collections import Counter
for p in [5,7,11,13,17,19,23,29,31,59,61,67,71,101]:
    sizes=Counter()
    for a in range(p):
        for b in range(p):
            if (4*a**3+27*b**2)%p==0: continue
            npts=1+sum(1 for x in range(p) for y in range(p) if (y*y-x**3-a*x-b)%p==0)
            k=sum(1 for y in range(p) if (y*y-b)%p==0)
            sizes[npts-1-k+(p+1)]+=1   # E affine minus x=0, plus l0 incl O
    lo=math.ceil(2*p+2.5-math.sqrt(6*p+2.25)); hi=math.floor(2*p+2.5+math.sqrt(6*p+2.25))
    out=sorted(s for s in sizes if not lo<=s<=hi)
    print(p,"window",lo,hi,"sizes",min(sizes),max(sizes),"outside",out)
