import sys
sys.path.insert(0,'.')
from check import rank_mod
for p in [3,5,7,11,13]:
    # affine points (a,b); non-vertical lines b = a*y + c  -> index (y,c)
    rows=[]
    for y in range(p):
        for c in range(p):
            rows.append([1 if (b-a*y-c)%p==0 else 0 for a in range(p) for b in range(p)])
    r=rank_mod(rows,p*p,p)
    print(p, "rank of affine incidence (nonvertical lines x points) mod p =", r, " p(p+1)/2 =", p*(p+1)//2)
