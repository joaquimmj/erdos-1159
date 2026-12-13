import itertools, random
from collections import Counter
# --- verify c_B witnesses independently: blocking + loads + Lemma3(d) identity + splittings brute/max
W = {
7:(5,[[0,1],[0,6],[0,1],[1,2],[0,2],[2,3],[1,2]],[0]),
11:(5,[[0,1],[0,3],[7,10],[3,4],[2,7],[0,7],[6,7],[1,3],[5,6],[2,5],[1,3]],[0,2,3,5,7]),
13:(5,[[0,1],[0,12],[7,10],[0,6],[5,7],[8,12],[0,3],[2,7],[6,10],[4,6],[0,9],[6,9],[9,11]],[1,2,4,10,11]),
17:(6,[[0,1],[0,1],[0,5],[4,5],[4,7],[3,8],[0,12],[12,15],[1,4],[13,16],[2,5],[10,12],[0,9],[15,16],[11,12],[6,9],[14,16]],[2,6,7,8,14,16]),
19:(7,[[0,1],[0,3],[2,9],[2,4],[11,17],[10,15],[11,12],[2,6],[17,18],[7,8],[13,14],[3,4],[12,16],[13,18],[0,4],[8,11],[5,17],[14,16],[17,18]],[3,9,10,14,15,16,18]),
}
for p,(C,cols,T) in W.items():
    pts=[(x,y) for x in range(p) for y in cols[x]]
    assert all(cols[x][0]!=cols[x][1] for x in range(p))
    ok=True; tot=0; mx=0; nreg=0; bijslopes=[]
    for m in range(p):
        L=Counter((y-m*x)%p for x,y in pts)
        ex=1 if m in T else 0
        loads=[L[b]+ex for b in range(p)]
        if min(loads)<1: ok=False
        mx=max(mx,max(loads))
        tot+=sum((C-x)*(x-1) for x in loads)
        if all(L[b]==2 for b in range(p)): nreg+=1
    # vertical lines: 2 points; line at infinity |T|
    mx=max(mx,2,len(T))
    pred=(C-4)*p*p+4*p+(C-4)*p*len(T)
    # brute-force max |D_h| over splittings when feasible, else random+exact via graph
    best=0; 
    if p<=13:
        for bits in range(1<<p):
            h=[cols[x][(bits>>x)&1] for x in range(p)]
            k=sum(1 for m in range(p) if len(set((h[x]-m*x)%p for x in range(p)))==p)
            best=max(best,k)
    else: best=None
    print(p,"C",C,"|T|",len(T),"blocking",ok,"cap",mx,"identity",tot,pred,tot==pred,"2reg",nreg,"bruteMaxD",best)
