import sys
from math import gcd
p,r,C=map(int,sys.argv[1:4]); g1=gcd(r,p-1); g2=gcd(r-1,p-1)
P1=set(pow(x,g1,p) for x in range(1,p)); P2=set(pow(x,g2,p) for x in range(1,p))
nT=0;nsol=0;ks=set()
for line in sys.stdin:
    if line.startswith('#'): continue
    T=list(map(int,line.split())); nT+=1; k=len(T)
    inv=[pow(c,p-2,p) for c in T]
    m1=[sum(1 for i in inv if b*i%p in P1) for b in range(1,p)]
    m2=[sum(1 for i in inv if b*i%p in P2) for b in range(1,p)]
    for V in [(a,b,c) for a in (0,1) for b in (0,1) for c in (0,1)]:
        if not (1<=k+V[1]<=C): continue
        if min(V[1]+V[2],V[0]+V[2],V[0]+V[1])<1: continue
        if all(1<=V[0]+g1*x<=C for x in m1) and all(1<=V[2]+g2*x<=C for x in m2):
            nsol+=1; break
print(f"p={p} r={r} C={C}: generic-valid T={nT}, full solutions(T with some V)={nsol}")
