"""Where does the degree budget e(e-1) of D = Disc_X G go on a real set? (exploration, Klein's set)"""
import sys
from geom import *
from check_real import frame, apply
from collections import Counter
p=int(sys.argv[2]); S=load(sys.argv[1],p); s=len(S); pts,size,v=structure(S,p)
stats=Counter()
for L in pts:
    w=size[L]; e=s-w-p
    if not (0<=e<=p-2 and s<3*p+3-2*w): continue
    V=next(R for R in S if on(L,R,p)); U=next(R for R in pts if on(L,R,p) and R!=V); O=next(R for R in pts if not on(L,R,p))
    M=frame([U,V,O],p)
    A=[]; Sm=set()
    for B in S:
        b=apply(M,B,p); Sm.add(b)
        if b[2]: zi=pow(b[2],-1,p); A.append((b[0]*zi%p,b[1]*zi%p))
    R=[[1]]
    for a_,b_ in A:
        lin=trim([(-b_)%p,a_%p]); new=[[] for _ in range(len(R)+1)]
        for i,c in enumerate(R): new[i+1]=padd(new[i+1],c,p); new[i]=padd(new[i],pmul(c,lin,p),p)
        R=new
    G=R[p:p+e+1]; D=resultant(G,[pmul([i],G[i],p) for i in range(1,e+1)],p)
    Mdir=[m for m in range(p) if norm((1,m,0),p) not in Sm]; Sdir=[m for m in range(p) if m not in Mdir]
    need=sum(max(sum(1 for a,b in A if (b-m*a)%p==c)-2,0) for m in Mdir for c in range(p))
    oM=sum(ordat(D,m,p) for m in Mdir); oS=sum(ordat(D,m,p) for m in Sdir); oinf=e*(e-1)-(len(D)-1)
    stats[(w,e*(e-1),need,oM,oS,oinf)]+=1
for k,c in sorted(stats.items()): print('w=%d budget=%d need(M)=%d ordM=%d ordSdirs=%d ordV=%d rest=%d'%(k[0],k[1],k[2],k[3],k[4],k[5],k[1]-k[3]-k[4]-k[5]),'x',c)
