# exhaustive: does any union of 4 (or k) Kestenband arcs block PG(2,q^2)?  WLOG 0 in J (Singer translation).
import sys, itertools
from kmodel import build, hist
q=int(sys.argv[1]); k=int(sys.argv[2])
M=build(q); h=hist(M); n1=M['n1']
mask=[0]*n1
for P in range(n1):
    m=0
    for g in range(n1):
        if h[(P+g)%n1]: m|=1<<g
    mask[P]=m
FULL=(1<<n1)-1
found=0
def rec(start,depth,cur,J):
    global found
    if depth==0:
        if cur==FULL: found+=1
        return
    # prune: need cover remaining
    for P in range(start,n1):
        rec(P+1,depth-1,cur|mask[P],J+[P])
rec(1,k-1,mask[0],[0])
print(q,k,"blocking J containing 0:",found)
