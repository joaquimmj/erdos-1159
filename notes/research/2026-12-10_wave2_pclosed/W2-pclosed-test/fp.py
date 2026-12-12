import json,sys
from fol import *
from collections import Counter, defaultdict
def fingerprint(S,lines,ptl):
    ld=loads(S,lines); Ss=set(S)
    # point types
    pt=[tuple(sorted(ld[li] for li in ptl[i])) for i in S]
    # refine once: line type = sorted point types of S-points on line, for rich lines
    ptd={i:pt[k] for k,i in enumerate(S)}
    lt=sorted(tuple(sorted(ptd[i] for i in L if i in Ss)) for li,L in enumerate(lines) if ld[li]>=2)
    return hash((tuple(sorted(pt)),tuple(lt)))
if __name__=="__main__":
    cache={}
    T=defaultdict(lambda: defaultdict(set))
    for fn in sys.argv[1:]:
        for l in open(fn):
            r=json.loads(l); q=r['q']
            if q not in cache:
                F=Field(q); pts,idx,lines=pg(F)
                ptl=[[li for li,L in enumerate(lines) if i in L] for i in range(len(pts))]
                cache[q]=(lines,ptl)
            lines,ptl=cache[q]
            h=fingerprint(r['S'],lines,ptl)
            T[(q,r['maxload'],r['s'])][h].add((r['pclosed'],r.get('fdeg')))
    for k in sorted(T):
        cls=T[k]
        pc=sum(1 for h in cls if any(x[0] for x in cls[h])); npc=sum(1 for h in cls if any(not x[0] for x in cls[h]))
        mixed=sum(1 for h in cls if len({x[0] for x in cls[h]})>1)
        print(k,'classes',len(cls),'pclosed',pc,'not',npc,'mixed(fingerprint collision)',mixed, 'fdegs',Counter(x[1] for h in cls for x in cls[h] if x[0]))
