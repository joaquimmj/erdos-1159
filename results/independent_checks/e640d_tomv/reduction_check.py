import itertools, random
p=13; s=27; t4=40
# t from (E1): lines, flags, pairs
sol=[(t1,t2,t3) for t2 in range(184) for t3 in range(184) for t1 in [183-t4-t2-t3]
     if t1>=0 and t1+2*t2+3*t3+4*t4==14*s and t2+3*t3+6*t4==s*(s-1)//2]
print("t",sol)
ST=[(v1,v2,v3,v4) for v1 in range(1,15) for v2 in range(15) for v3 in range(15) for v4 in range(4,7) if v1+v2+v3+v4==14 and v2+2*v3+3*v4==26]
print("S-types",ST)
OT=[(v1,1,v3,v4) for v1 in range(15) for v3 in range(15) for v4 in range(15) if v1+1+v3+v4==14 and v1+2+3*v3+4*v4==27]
print("Q-types",OT)
# 12 values in {0,2,4} sum 28 with at most one 4
print("<=1 four possible:", any(sum(c)==28 for c in itertools.product([0,2,4],repeat=12) if c.count(4)<=1))
# all 3-edge simple graphs up to iso: odd-degree count
V=range(6); E=list(itertools.combinations(V,2)); seen=set()
for g in itertools.combinations(E,3):
    deg=[sum(v in e for e in g) for v in V]
    seen.add((tuple(sorted(d for d in deg if d)), sum(d%2 for d in deg)))
print("graphs",seen)
# orbits of 4-subsets under AGL(1,13)
orb=set(min(tuple(sorted((a*x+g)%p for x in F)) for a in range(1,p) for g in range(p)) for F in itertools.combinations(range(p),4))
print("orbits",len(orb))
# lemma on random 25-sets
for trial in range(50):
    A=random.sample([(a,b) for a in range(p) for b in range(p)],25)
    for k in range(1,13):
        Sig=sum(a**k for a,b in A)%p
        vals=[(sum((b-m*a)**k for a,b in A)-(-m)**k*Sig)%p for m in range(p)]
        # check degree <= k-1 via k-th finite differences / interpolation from first k points
        from math import comb
        for m0 in range(p):
            d=sum((-1)**(k-j)*comb(k,j)*vals[(m0+j)%p] for j in range(k+1))%p
            assert d==0,(k,m0)
print("lemma ok")
