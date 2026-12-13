import itertools
N=273; ORD=4095
def mul(a,b,poly,n):
    r=0
    while b:
        if b&1: r^=a
        b>>=1; a<<=1
        if a>>n: a^=poly
    return r
for taps in itertools.combinations(range(1,12),3):
    poly=(1<<12)|1|sum(1<<t for t in taps)
    exp=[0]*ORD; x=1; ok=True
    for i in range(ORD):
        exp[i]=x; x=mul(x,2,poly,12)
        if x==1 and i<ORD-1: ok=False;break
    if ok and x==1: break
D=[i for i in range(N) if exp[i]^exp[(i*16)%ORD]^exp[(i*256)%ORD]==0]
assert len(D)==17
A=[0]*21
for d in D: A[d%21]+=1
print(21,3,*A)
