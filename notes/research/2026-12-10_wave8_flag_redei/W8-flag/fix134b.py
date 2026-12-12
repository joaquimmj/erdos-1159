import sys
from fixq import run134
from flag import Flag
for r in range(3,int(sys.argv[1]),2):
    q=3*r+2
    def obj(F):
        o={}
        for b in F.Pout:
            m=b[2]//3
            if m>2: o[F.Z[b]]=1000
        return o
    F,st,sol=run134(r,{r-1:5*r+6, r-2:r-3},60,obj)
    zs={k[1]:v for k,v in sol.items() if k[0]=='z' and v} if sol else None
    ws={k[2]:v for k,v in sol.items() if k[0]=='w' and v and k[1]>1} if sol else None
    print(r,st,'z',zs,flush=True)
