import itertools
from pysat.card import CardEnc,EncType
from pysat.solvers import Cadical153
# GF(4): elements 0,1,2=w,3=w+1; add = xor; mul table
def mul(a,b):
    r=0
    for i in range(2):
        if b>>i&1: r^=a<<i
    if r&4: r^=0b111
    return r
F=range(4)
pts=[]
for v in itertools.product(F,repeat=3):
    if v==(0,0,0): continue
    # normalise: first nonzero =1
    f=[c for c in v if c][0]
    if f==1: pts.append(v)
def dot(a,b):
    r=0
    for x,y in zip(a,b): r^=mul(x,y)
    return r
lines=[[i for i,p in enumerate(pts) if dot(p,L)==0] for L in pts]
assert len(pts)==21 and all(len(L)==5 for L in lines)
n=21
for s in [6,8,9,11,12,14,15]:
    cl=[]
    for L in lines:
        for bits in itertools.product([0,1],repeat=5):
            if sum(bits) not in (1,2,4):
                cl.append([(-(L[i]+1) if b else L[i]+1) for i,b in enumerate(bits)])
    enc=CardEnc.equals(lits=list(range(1,n+1)),bound=s,top_id=n)
    S=Cadical153(bootstrap_with=cl+enc.clauses)
    r=S.solve(); cnt=0
    print(4,s,r)
