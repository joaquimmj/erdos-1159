# sanity check of the obstruction families (k=1 and k=2) of minimal blocking sets in PG(2,q)
import random,sys
from gf import pg
def is_minimal_blocking(L,B,ptlines):
    B=set(B); load=[len(B.intersection(l)) for l in L]
    if min(load)==0: return False,"not blocking"
    for x in B:
        if not any(load[j]==1 for j in ptlines[x]): return False,"point without tangent"
    return True,""
def setup(q):
    pts,L=pg(q); n=len(pts)
    ptlines=[[] for _ in range(n)]
    for j,l in enumerate(L):
        for i in l: ptlines[i].append(j)
    return pts,L,ptlines
def fam1(q,L,ptlines,rng):
    ell=L[0]; O=ell[0]
    others=[j for j in ptlines[O] if j!=0]
    T=[rng.choice([i for i in L[j] if i!=O]) for j in others]
    return [i for i in ell if i!=O]+T
def fam2(q,L,ptlines,rng,a):
    ell=L[0]; O1,O2=ell[0],ell[1]
    rows=[j for j in ptlines[O1] if j!=0]; cols=[j for j in ptlines[O2] if j!=0]
    Ls=[set(l) for l in L]
    cell=lambda r,c: (Ls[r]&Ls[c]).pop()
    while True:
        R1=rng.sample(range(q),a); C1=rng.sample(range(q),a)
        R2=[r for r in range(q) if r not in R1]; C2=[c for c in range(q) if c not in C1]
        f={r:rng.choice(C1) for r in R2}; g={c:rng.choice(R1) for c in C2}
        if set(f.values())==set(C1) and set(g.values())==set(R1): break
    T=[cell(rows[r],cols[f[r]]) for r in R2]+[cell(rows[g[c]],cols[c]) for c in C2]
    return [i for i in ell if i not in (O1,O2)]+T
if __name__=="__main__":
    rng=random.Random(1)
    for q in [7,8,9,11,13]:
        pts,L,ptl=setup(q)
        ok1=sum(is_minimal_blocking(L,fam1(q,L,ptl,rng),ptl)[0] for _ in range(200))
        a=max(1,q//4)
        res=[is_minimal_blocking(L,B:=fam2(q,L,ptl,rng,a),ptl) for _ in range(200)]
        ok2=sum(r[0] for r in res); why={r[1] for r in res if not r[0]}
        print(q,"fam1 minimal blocking:",ok1,"/200 size",2*q," fam2(a=%d):"%a,ok2,"/200 size",q-1+2*q-2*a,why)
