from base import *
A=allsets()
import random
random.seed(1)
for p in (5,7,11):
    P,L=inc(p)
    sets=A[p]
    out=Counter()
    for S in sets[:40]:
        ld=loads(p,S); s=len(S)
        tang=[i for i in range(len(L)) if ld[i]==1]
        for li in tang[:3]:
            aff,ctx,R,G,H=setup(p,S,li,P,L)
            d=G.total_degree()
            if d>=p: continue
            D=G.discriminant('T')
            Du=univ(p,D,ctx)
            c,fac=Du.factor()
            rat=sum(e for f,e in fac if f.degree()==1)
            nr=[(f.degree(),e) for f,e in fac if f.degree()>1]
            t,cnt=secstats(p,aff)
            N=t[2]+t[3]+t[4]; Rr=t[3]+2*t[4]
            print(p,s,d,'degD',Du.degree(),'d(d-1)',d*(d-1),'rat',rat,'Rrat',Rr,'N',N,'nonrat',sorted(nr), 'degH',H.total_degree())
