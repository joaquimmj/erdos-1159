import json,sys
from fol import *
from fp import fingerprint
from collections import Counter, defaultdict
q=int(sys.argv[1]); F=Field(q); pts,idx,lines=pg(F)
ptl=[[li for li,L in enumerate(lines) if i in L] for i in range(len(pts))]
reps={}
for fn in sys.argv[2:]:
    for l in open(fn):
        r=json.loads(l)
        if r['q']!=q: continue
        h=fingerprint(r['S'],lines,ptl)
        reps.setdefault(h,[]).append(r)
out=[]
for h,rs in reps.items():
    r=rs[0]; S=r['S']; ld=loads(S,lines); Ss=set(S)
    nsec=Counter(sum(1 for li in ptl[i] if ld[li]>=2) for i in S)
    out.append((r['s'],r['maxload'],r['pclosed'],len(rs),r['spec'],dict(sorted(nsec.items())),r.get('log_null'),sorted({x.get('log_null') for x in rs})))
for o in sorted(out,key=str): print(*o)
