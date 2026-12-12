import sys,numpy as np
from fld import model
from collections import Counter
for q in map(int,sys.argv[1:]):
    N,m,D,Dp=model(q)
    lines=[set(((Dp+a)%m).tolist()) for a in range(m)]
    h=np.bincount(D%m,minlength=m)
    out={'q':q,'hist':dict(Counter(h.tolist()))}
    # all lines of Pi: profile of D-s equals shift
    for s in range(0,N,max(1,N//50)):
        hs=np.bincount(((D-s)%N)%m,minlength=m); assert all(hs[P]==h[(P+s)%m] for P in range(m))
    # dual arc of H-orbit: lines D - s - j*m, j: each point on <=2
    s=5; cnt=np.zeros(N,int)
    for j in range(q*q-q+1): cnt[(D-s-j*m)%N]+=1
    out['Horbit dual arc maxdeg']=int(cnt.max())
    one=[P for P in range(m) if h[P]==1]
    if q%2:
        meet=[len(L&set(one)) for L in lines]
        tang=[a for a in range(m) if meet[a]==1]
        ntan=Counter(P for a in tang for P in lines[a])
        ok=max(meet)<=2 and len(one)==q+1
        ok&=all((h[P]==0)==(ntan[P]==2) and (h[P]==2)==(ntan[P]==0 and h[P]!=1) for P in range(m))
        out['conic/ext/int ok']=ok
    else:
        V=set(one); isl=V in lines
        O=[a for a in range(m) if lines[a]!=V and all(h[P]!=2 for P in lines[a]) and len(lines[a]&V)==1]
        allO=[lines[a] for a in O]+[V]
        cov=Counter(P for L in allO for P in L)
        ok= isl and len(O)==q+1 and max(cov.values())<=2
        ok&=all((h[P]==0)==(cov[P]==2 and P not in V) and (h[P]==2)==(cov[P]==0) for P in range(m))
        out['line+dual hyperoval ok']=ok
    print(out,flush=True)
