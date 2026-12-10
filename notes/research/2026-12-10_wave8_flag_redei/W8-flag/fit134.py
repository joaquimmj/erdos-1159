import sys
from fixq import run134
res={}
for r in range(5,int(sys.argv[1]),2):
    C=(r+1,0,4,2*r-2); E=(r,0,7,2*r-4)
    def obj(F):
        o={}
        for b in F.Pout:
            if b[2]//3>2: o[F.Z[b]]=10**6
        for (i,M),v in F.W.items():
            nE=M.count(E)
            if i>=3: o[v]=o.get(v,0)+ [0,1,30,900,27000][nE]*(1 if i==3 else 2)
        return o
    F,st,sol=run134(r,{r-1:5*r+6, r-2:r-3},60,obj)
    ws={(k[1],k[2].count(E)):v for k,v in sol.items() if k[0]=='w' and v and k[1]>1}
    print(r,st,sorted(ws.items()),flush=True)
