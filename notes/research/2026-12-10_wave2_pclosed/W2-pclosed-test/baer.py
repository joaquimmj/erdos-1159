import json,sys
from analyze import *
# Baer subplane of PG(2,q^2) with q^2 = Q: points with coords in subfield GF(sqrt Q)
Q=int(sys.argv[1]); F=Field(Q); pts,idx,lines=pg(F)
sub=[x for x in range(Q) if F.MUL[x, x] is not None and (lambda y: y)(x) is not None]
r=int(round(Q**0.5))
# subfield = {x: x^r = x}
def pw(x,e):
    y=1
    for _ in range(e): y=F.MUL[y,x]
    return y
sub=[x for x in range(Q) if pw(x,r)==x]
B=[i for i,p in enumerate(pts) if all(c in sub for c in p)]
print(len(B), Counter(loads(B,lines)))
r_=analyze(F,B,pts,lines); print(r_)
json.dump([B],open(f'baer{Q}.json','w'))
