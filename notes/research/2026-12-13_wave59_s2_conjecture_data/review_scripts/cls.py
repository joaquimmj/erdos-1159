from math import gcd
n=26
def cls(tr):
    out=set()
    for u in range(1,n):
        if gcd(u,n)!=1: continue
        v=[(u*x)%n for x in tr]
        for c in v:
            w=tuple(sorted((x-c)%n for x in v))
            out.add(w)
    return out
for tr in [(0,1,3),(0,1,5),(0,1,8),(0,1,4)]:
    C=cls(tr)
    reps=sorted([w for w in C], key=lambda w:w[2])
    print(tr, reps[:6])
