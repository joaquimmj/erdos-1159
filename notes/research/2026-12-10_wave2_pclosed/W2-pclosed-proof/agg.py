import json,sys
from collections import Counter
from pgp import *
from oned import info
from tst import status, minimal
p=int(sys.argv[1]); P,idx,Lines=build(p)
c=Counter()
for fn in sys.argv[2:]:
    for S in json.load(open(fn)):
        inf=info(S,p,P,Lines)
        allmult=all(k!='phi0' and k[4] for k in inf)
        c[(len(S),max(loads(S,Lines)),minimal(S,Lines),status(S,p,P,Lines),'all1Dmult' if allmult else 'some-not')]+=1
for k,v in sorted(c.items()): print(k,v)
