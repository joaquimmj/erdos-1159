import sys, numpy as np
from kmodel import build, plane_q, hist
from collections import Counter
for q in map(int,sys.argv[1:]):
    M=build(q); inc=plane_q(M); h=hist(M); n1=M['n1']
    assert h.sum()==q*q+1
    cnt=Counter(h.tolist())
    C=np.nonzero(h==1)[0]
    meet=inc[:,C].sum(axis=1)
    arc = meet.max()<=2
    tang=np.nonzero(meet==1)[0]
    ntan=inc[tang].sum(axis=0)   # number of tangents through each point
    res={'q':q,'hist':dict(cnt),'|C|':len(C),'arc':bool(arc),'#tangents':len(tang)}
    if q%2:
        ok0=all(ntan[P]==2 for P in range(n1) if h[P]==0)
        ok2=all(ntan[P]==0 for P in range(n1) if h[P]==2)
        res['h0<=>external']=ok0 and (cnt[0]==q*(q+1)//2); res['h2<=>internal']=ok2 and (cnt[2]==q*(q-1)//2)
    else:
        isline=any(set(((M['Dp']+a)%n1).tolist())==set(C.tolist()) for a in range(n1))
        res['C is a line']=isline
        # nucleus-type check: for q even, points off line: h=2 count, h=0 count
        res['h0,h2 counts']=(cnt[0],cnt[2],q*(q+1)//2,q*(q-1)//2)
    # direct check of a few other lines D-s (independent recount)
    D=M['D']; N=M['N']
    for s in [1,7,12345%N, N-3]:
        hs=np.bincount(((D-s)%N)%n1,minlength=n1)
        assert all(hs[P]==h[(P+s)%n1] for P in range(n1))
    print(res, flush=True)
