# Independent: point variables + x_p <-> x_{Ap}, each line 1..4 points (all 5-subsets forbidden). No symmetry breaking.
import sys, itertools, json
q=13
def norm(v):
    for c in v:
        if c%q:
            inv=pow(c,-1,q); return tuple(x*inv%q for x in v)
pts=sorted({norm((a,b,c)) for a in range(q) for b in range(q) for c in range(q) if (a,b,c)!=(0,0,0)})
idx={p:i for i,p in enumerate(pts)}; assert len(pts)==183
lines=[[i for i,p in enumerate(pts) if sum(x*y for x,y in zip(l,p))%q==0] for l in pts]
assert all(len(L)==14 for L in lines)
for n,A in enumerate(json.load(open(sys.argv[1]))['reps']):
    A=A['A']; n=n
    if n==0: continue
    img=[idx[norm(tuple(sum(A[i][j]*p[j] for j in range(3)) for i in range(3)))] for p in pts]
    assert sorted(img)==list(range(183))
    # projective order
    k,cur=1,img[:]
    while cur!=list(range(183)): cur=[img[c] for c in cur]; k+=1
    cl=[]
    for L in lines:
        cl.append([i+1 for i in L])
        cl+= [[-(i+1) for i in T] for T in itertools.combinations(L,5)]
    for i in range(183):
        if img[i]!=i: cl+= [[-(i+1),img[i]+1],[i+1,-(img[i]+1)]]
    fn=f'cnf/c{n}.cnf'
    with open(fn,'w') as f:
        f.write(f'p cnf 183 {len(cl)}\n'); f.writelines(' '.join(map(str,c))+' 0\n' for c in cl)
    fixed=sum(img[i]==i for i in range(183))
    print(n,'proj order',k,'fixed pts',fixed,'orbits',len({min(o) for o in [[ (lambda i: i)(i)] for i in range(183)]}) if False else '', fn)
