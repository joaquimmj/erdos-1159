import json,sys
from fol import *
from fp import fingerprint
from collections import Counter, defaultdict
def classes(q,files):
    F=Field(q); pts,idx,lines=pg(F)
    ptl=[[li for li,L in enumerate(lines) if i in L] for i in range(len(pts))]
    reps={}
    for fn in files:
        for l in open(fn):
            r=json.loads(l)
            if r['q']!=q: continue
            S=r['S']; ld=loads(S,lines)
            minimal=all(any(ld[li]==1 for li in ptl[i]) for i in S)
            if not minimal: continue
            h=fingerprint(S,lines,ptl)
            reps.setdefault(h,[]).append(r)
    rows=[]
    for h,rs in reps.items():
        r=rs[0]; S=r['S']; ld=loads(S,lines); s=len(S); d=s-q-1
        nsec=Counter(sum(1 for li in ptl[i] if ld[li]>=2) for i in S)
        R=sum(1 for k in ld if k>=2)
        pcs={x['pclosed'] for x in rs}
        rows.append(dict(q=q,s=s,d=d,cap=max(ld),n=len(rs),pclosed=pcs.pop() if len(pcs)==1 else 'MIXED',logFp=max(x.get('log_null_Fp',0) for x in rs),
            excess=d*d+d+1-R,allPfull=(nsec[d+1]==s),nsec=dict(sorted(nsec.items())),spec=r['spec'],S=S))
    return rows
if __name__=="__main__":
    q=int(sys.argv[1]); rows=classes(q,sys.argv[2:])
    for r in sorted(rows,key=lambda r:(r['s'],r['cap'],str(r['pclosed']))):
        print(r['s'],r['d'],r['cap'],r['n'],'PC' if r['pclosed']==True else r['pclosed'],'logFp',r['logFp'],'excess',r['excess'],'allPfull',r['allPfull'],r['nsec'],r['spec'])
