import json,sys
from collections import Counter
from pgp import *
for p in [5,7]:
    P,idx,Lines=build(p); sols=json.load(open(f"cap4_p{p}.json"))
    stats=Counter(); bad=0
    for S in sols:
        ld=loads(S,Lines); t=Counter(ld); s=len(S); D=t[2]+t[3]
        case = 'A' if (s-p-1)%3==0 else ('C' if (s-1)%3==0 else 'B')
        stats[(s,case,t[1],t[2],t[3],t[4])]+=1
        if D<p-1: bad+=1
    print("p",p,"violations of D>=q-1:",bad)
    for k,v in sorted(stats.items()): print(k,v)
