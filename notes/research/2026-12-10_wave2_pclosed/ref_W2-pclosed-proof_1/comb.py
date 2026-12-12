import json,sys
sys.path.insert(0,'../W2-pclosed-proof')
from pgp import build,loads
from collections import Counter
def minimal(S,Lines):
    s=set(S)
    return all(any(x in L and sum(1 for i in L if i in s)==1 for L in Lines) for x in S)
for p,f in [(5,'../A03/cap4_p5.json'),(7,'../A03/cap4_p7.json'),(7,'../A03/c4p7s13.json'),(7,'../A03/c5p7s13.json'),(7,'../W2-pclosed-proof/g_p7_c5_s12.json'),(7,'../W2-pclosed-proof/g_p7_c5_s13.json'),(11,'../A03/klein11.json')]:
    P,idx,Lines=build(p); res=Counter(); seen=set()
    for S in json.load(open(f)):
        key=tuple(sorted(S))
        if key in seen: continue
        seen.add(key)
        ld=loads(S,Lines); s=len(S)
        if min(ld)<1: res[('notblocking',s)]+=1; continue
        t3=sum(1 for x in ld if x>=3)
        pred=(7*(s-1)**2+s)%p
        res[(s,max(ld),minimal(S,Lines),'cong' if t3%p==pred else 'NOcong',t3%p,pred)]+=1
    print(f); [print('  ',k,v) for k,v in sorted(res.items(),key=str)]
