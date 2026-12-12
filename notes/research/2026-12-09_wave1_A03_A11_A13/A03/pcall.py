import json,sys
from pgp import *
from pcurv import run
p=int(sys.argv[1]); P,idx,Lines=build(p); sols=json.load(open(sys.argv[2]))
from collections import Counter
c=Counter()
for S in sols:
    if len(S)<=2*p:
        r=run(S,p,P,Lines); c[r]+=1
print(c)
