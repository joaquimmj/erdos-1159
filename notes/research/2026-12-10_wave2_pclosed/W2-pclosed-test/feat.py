import json,sys
from fol import *
from collections import Counter, defaultdict
def feats(F,S,lines,q):
    ld=loads(S,lines); s=len(S); d=s-q-1
    Sset=set(S)
    ptl=defaultdict(list)
    for li,L in enumerate(lines):
        for i in L:
            if i in Sset: ptl[i].append(ld[li])
    nP=[sum(1 for k in ptl[P] if k>=2) for P in S]   # secants through P
    eqP=sum(1 for n in nP if n==d+1)
    R=sum(1 for k in ld if k>=2)
    return dict(allP_eq=(eqP==s), nP_eq=eqP, Rsing=R, tot=d*d+d+1, t2=Counter(ld).get(2,0))
if __name__=="__main__":
    out=defaultdict(Counter)
    for fn in sys.argv[1:]:
        for l in open(fn):
            r=json.loads(l); q=r['q']
            if q not in out['F']: pass
    cache={}
    C=Counter()
    for fn in sys.argv[1:]:
        for l in open(fn):
            r=json.loads(l); q=r['q']
            if q not in cache:
                F=Field(q); cache[q]=(F,pg(F))
            F,(pts,idx,lines)=cache[q]
            f=feats(F,r['S'],lines,q)
            C[(q,r['maxload'],r['s'],r['pclosed'],f['allP_eq'],f['Rsing']==f['tot'],f['t2']==0)]+=1
    print("(q,cap,s,pclosed,allP_tangent_equality,allSingRational,t2==0): count")
    for k,v in sorted(C.items(),key=str): print(k,v)
