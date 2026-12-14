# independent Singer difference set of PG(2,64) via GF(2^18) with a different poly; search poly
import itertools, json, sys
N=4161; ORD=(1<<18)-1
def mul(a,b,poly):
    r=0
    while b:
        if b&1: r^=a
        b>>=1; a<<=1
        if a>>18: a^=poly
    return r
def pw(a,e,poly):
    r=1
    while e:
        if e&1: r=mul(r,a,poly)
        a=mul(a,a,poly); e>>=1
    return r
def primitive(poly):
    if pw(2,ORD,poly)!=1: return False
    return all(pw(2,ORD//p,poly)!=1 for p in (3,7,19,73))
for taps in itertools.combinations(range(1,18),3):
    poly=(1<<18)|1|sum(1<<t for t in taps)
    if primitive(poly): break
print("poly taps",taps)
# exp table
exp=[0]*ORD; x=1
for i in range(ORD):
    exp[i]=x; x=mul(x,2,poly)
assert x==1
# GF(64) inside = powers omega^(4161 k). Points = omega^i, i mod 4161. Line through origin-hyperplane: Tr_{64}(omega^i)=0
D=[i for i in range(N) if exp[i]^exp[(i*64)%ORD]^exp[(i*4096)%ORD]==0]
assert len(D)==65
c=[0]*N
for a in D:
    for b in D:
        if a!=b: c[(a-b)%N]+=1
assert all(v==1 for v in c[1:])
json.dump(D,open("D.json","w")); print("ok",D[:8])
