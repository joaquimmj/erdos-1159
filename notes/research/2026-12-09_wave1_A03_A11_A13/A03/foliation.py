import json,sys
from collections import defaultdict
from pgp import *
from redei import *
def div_mpm(R,p):
    # divide R(T,m) by m^p - m exactly in m
    byT=defaultdict(dict)
    for (i,j),c in R.items(): byT[i][j]=c
    K={}
    for i,poly in byT.items():
        cur=dict(poly); q={}
        while True:
            big=[j for j in cur if j>=p and cur[j]%p]
            if not big: break
            j=max(big)
            c=cur.get(j,0)
            if c:
                q[j-p]=(q.get(j-p,0)+c)%p
                cur[j]=0; cur[j-p+1]=(cur.get(j-p+1,0)+c)%p
        assert all(v%p==0 for v in cur.values()), "not divisible"
        for j,c in q.items():
            if c: K[(i,j)]=c
    return K
def subst_line(Poly,a,b,p):
    # substitute T = b - a m ; return poly in m as dict
    out=defaultdict(int)
    # (b - a m)^i expand
    from math import comb
    for (i,j),c in Poly.items():
        for k in range(i+1):
            coef=comb(i,k)*pow(b,i-k,p)*pow(-a,k,p)*c
            out[j+k]=(out[j+k]+coef)%p
    return {k:v for k,v in out.items() if v}
def check(S,p,P,Lines):
    ld=loads(S,Lines)
    Qi=S[0]; tl=[li for li,L in enumerate(Lines) if ld[li]==1 and Qi in L][0]
    aff=normalize(S,P,Lines,p,Qi,tl)
    H=H_of(aff,p); G,R=divTpT(H,p); K=div_mpm(R,p)
    ok=True
    for (a,b) in aff:
        V={}
        for k,c in K.items(): V[k]=(V.get(k,0)-c)%p
        for k,c in G.items(): V[k]=(V.get(k,0)+a*c)%p
        V={k:v for k,v in V.items() if v}
        if subst_line(V,a,b,p): ok=False
    # radial check at 4-points: linear parts
    return ok, max(i+j for (i,j) in K) if K else -1, max(i+j for (i,j) in G)
if __name__=="__main__":
    p=int(sys.argv[1]); P,idx,Lines=build(p); sols=json.load(open(sys.argv[2]))
    for S in sols[:int(sys.argv[3])]: print(len(S),check(S,p,P,Lines))
