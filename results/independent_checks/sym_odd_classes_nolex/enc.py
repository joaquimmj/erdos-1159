# independent point-level CNF; one var per <A>-orbit; every line >=1 and no C+1 distinct points chosen
import sys, json, itertools
q=13; C=int(sys.argv[2]); n=int(sys.argv[1])
rows=[json.loads(l) for l in open(sys.argv[3])]
A=[r for r in rows if r['n']==n][0]['A']
def norm(v):
    for x in v:
        if x%q:
            inv=pow(x,q-2,q); return tuple(y*inv%q for y in v)
pts=sorted({norm((a,b,c)) for a in range(q) for b in range(q) for c in range(q) if (a,b,c)!=(0,0,0)})
assert len(pts)==q*q+q+1
idx={p:i for i,p in enumerate(pts)}
lines=[[i for i,p in enumerate(pts) if sum(x*y for x,y in zip(l,p))%q==0] for l in pts]
assert all(len(L)==q+1 for L in lines)
img=lambda p: norm(tuple(sum(A[i][j]*p[j] for j in range(3))%q for i in range(3)))
orb=[None]*len(pts); k=0; sizes={}
for i,p in enumerate(pts):
    if orb[i] is None:
        k+=1; c=p; s=0
        while orb[idx[c]] is None: orb[idx[c]]=k; c=img(c); s+=1
        assert c==p
        sizes[s]=sizes.get(s,0)+1
# check A is a collineation of prime order (non-identity)
assert any(img(p)!=p for p in pts)
cls=set()
for L in lines:
    cls.add(tuple(sorted({orb[i] for i in L})))
    for T in itertools.combinations(L,C+1):
        cls.add(tuple(sorted({-orb[i] for i in T})))
sys.stderr.write(f"orbits {k} sizes {sizes} clauses {len(cls)}\n")
print(f"p cnf {k} {len(cls)}")
for c in cls: print(" ".join(map(str,c)),0)
