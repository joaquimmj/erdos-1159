import itertools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from planes import GF
# PG(2,16) as GF(16^3)=GF(2^12): points = g^i mod 273; line 'trace zero' set D
F=GF(2,12); q=16; N=273
# element x in GF(4096); subfield GF(16) = {x: x^16=x}; Tr_{4096/16}(x)=x+x^16+x^256
def tr(x):
    return int(F.add[F.add[x,F.pw(x,16)],F.pw(x,256)])
D=[i for i in range(N) if tr(F.exp[i])==0]
assert len(D)==17
lines=[sorted((d+j)%N for d in D) for j in range(N)]
for sub in (13,39,21,7,3,91):
    step=N//sub
    orbs=[sorted(range(r,N,step)) for r in range(step)]  # cosets of subgroup of order sub
    # exhaustive over unions of orbits (if few)
    k=len(orbs)
    if k>21: continue
    found=0
    for mask in range(1,1<<k):
        S=set()
        for r in range(k):
            if mask>>r&1: S.update(orbs[r])
        ok=all(1<=len(S.intersection(L))<=4 for L in lines[:step])  # lines orbits also cosets: line j and j+step same orbit
        if ok: found+=1; ex=len(S)
    print('subgroup order',sub,'orbits',k,'cap4 unions',found, ex if found else '')
