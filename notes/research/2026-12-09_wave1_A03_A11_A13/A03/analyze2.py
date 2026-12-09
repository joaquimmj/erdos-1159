import json,sys,random
from collections import Counter
from pgp import *
from redei import *
from gf import *
def evalG_at(G,F,mstar,dT):
    # returns univariate poly in T over F
    powm=[F.one()]
    for _ in range(60): powm.append(F.mul(powm[-1],mstar))
    coeffs=[F.zero() for _ in range(dT+1)]
    for (i,j),c in G.items():
        coeffs[i]=F.add(coeffs[i],F.mul(F.const(c),powm[j]))
    return Ptrim(F,coeffs)
def analyze(S,p,P,Lines,F,verbose=False):
    ld=loads(S,Lines); Sset=set(S); out=[]
    for Qi in S[:3]:
        tls=[li for li,L in enumerate(Lines) if ld[li]==1 and Qi in L]
        if not tls: continue
        tl=tls[0]
        aff=normalize(S,P,Lines,p,Qi,tl)
        H=H_of(aff,p); G,R=divTpT(H,p)
        d=max(i+j for (i,j) in G); dT=max(i for (i,j) in G)
        # check fibres
        ram=0; t4=0
        for m0 in range(p):
            cnt=Counter((b-m0*a)%p for a,b in aff)
            assert all(1<=cnt[c]<=4 for c in range(p))
            ram+=sum(max(cnt[c]-2,0) for c in range(p)); t4+=sum(1 for c in range(p) if cnt[c]==4)
        res=[]
        for trial in range(3):
            ms=F.rand()
            g=evalG_at(G,F,ms,dT)
            g1=Pderiv(F,g); g2=Pderiv(F,g1)
            a=len(Pgcd(F,g,g1))-1; b=len(Pgcd(F,Pgcd(F,g,g1),g2))-1
            res.append((a,b))
        out.append(dict(s=len(S),d=d,dT=dT,ram=ram,t4p=t4,bez=d*(d-1),gcd=res))
    return out
if __name__=="__main__":
    p=int(sys.argv[1]); P,idx,Lines=build(p)
    F=GF(p,4)
    sols=json.load(open(sys.argv[2]))
    for S in sols[:int(sys.argv[3])]:
        if len(S)>2*p: continue
        for o in analyze(S,p,P,Lines,F): print(o)
