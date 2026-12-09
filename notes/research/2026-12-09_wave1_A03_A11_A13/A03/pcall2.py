import json,sys
from pgp import *
from pcurv import run
from collections import Counter
p=int(sys.argv[1]); P,idx,Lines=build(p)
c=Counter()
for f in sys.argv[2:]:
    for S in json.load(open(f)):
        if len(S)<=2*p:
            ld=loads(S,Lines); r=run(S,p,P,Lines); c[(len(S),max(ld),Counter(ld)[5] if max(ld)>=5 else 0,r[2])]+=1
for k,v in sorted(c.items()): print(k,v)
